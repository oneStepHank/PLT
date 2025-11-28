// Solve my self : N
// I asked the AI(Gemini) about how to transform/handle `if0` and `Rec` in the parse function.
//[Time] : 30min

import $ivy.`org.scala-lang.modules::scala-parser-combinators:2.1.1`
import scala.util.parsing.combinator._

// Define SimpleException
case class SimpleException(message: String) extends RuntimeException(message)

trait ExprValue
case class NumV(n: Int) extends ExprValue
case class ClosureV(param: Id, body: Expr, ds: DefrdSub) extends ExprValue

// Expression 
trait Expr
case class Num(n: Int) extends Expr
case class Add(lhs: Expr, rhs: Expr) extends Expr
case class Sub(lhs: Expr, rhs: Expr) extends Expr
case class Mul(lhs: Expr, rhs: Expr) extends Expr
case class Id(name: String) extends Expr
case class Fun(param: Id, body: Expr) extends Expr
case class App(ftn: Expr, arg: Expr) extends Expr
case class If0(testExpr: Expr, thenExpr: Expr, elseExpr: Expr) extends Expr
case class Rec(fname: Id, namedExpr: Expr, fstCall: Expr) extends Expr

// for Deffering Substitution
trait DefrdSub
case object MtSub extends DefrdSub
case class ASub(name: Id, value: ExprValue, saved: DefrdSub) extends DefrdSub
case class ARecSub(name: Id, var valueBox: ExprValue, ds:DefrdSub) extends DefrdSub

// [contract] lookup: Id, DefrdSub -> ExprValue
// [purpose] 
//  - To find the value (ExprValue) bound to a given identifier (name) in the environment (ds).
// [tests]
//  - lookup(Id("x"), ASub(Id("x"), NumV(10), MtSub)) == NumV(10)
//  - lookup(Id("count"), ARecSub(Id("count"), ClosureV(...), MtSub)) == ClosureV(...)
//  - lookup(Id("z"), MtSub) // Throws SimpleException
def lookup(name: Id, ds: DefrdSub): ExprValue = ds match {
    case MtSub => throw new SimpleException(s"Free Identfier: $name")
    case ASub(i,v,saved) => if (i==name) v else lookup(name, saved)
    case ARecSub(fname, valueBox, rest_ds) =>
        if (fname == name) valueBox
        else lookup(name, rest_ds)
}

// [contract] parse: String -> Expr
// [purpose] 
//  - To parse a user-input string (Concrete Syntax) into an Abstract Syntax Tree (Expr).
// [tests]
//  - parse("{+ 1 2}") == Add(Num(1), Num(2))
//  - parse("{with {x 5} {+ x x}}") == App(Fun(Id("x"), Add(Id("x"), Id("x"))), Num(5))
//  - parse("{rec {f {fun {n} n}} {f 10}}") == Rec(Id("f"), Fun(Id("n"), Id("n")), App(Id("f"), Num(10)))
//  - parse("{if0 0 1 2}") == If0(Num(0), Num(1), Num(2))
def parse(input: String): Expr = {
    object Parser extends RegexParsers {
    def int: Parser[Int] = """\d+""".r ^^ { _.toInt }
    def symbol: Parser[Id] = """[a-zA-Z_]\w*""".r ^^ { s => Id(s) }
    def wrap[T](parser: Parser[T]): Parser[T] = "{" ~> parser <~ "}"
    
    lazy val expr: Parser[Expr] = 
        int ^^ { case n => Num(n) } |   
        symbol |    
        wrap("+" ~> expr ~ expr) ^^ { case l ~ r => Add(l, r) } |   
        wrap("-" ~> expr ~ expr) ^^ { case l ~ r => Sub(l, r) } |   
        wrap("*" ~> expr ~ expr) ^^ { case l ~ r => Mul(l, r) } |   
        wrap("with" ~> wrap(symbol ~ expr) ~ expr) ^^ {case (Id(name) ~ value) ~ body 
             => App(Fun(Id(name), body), value)} |   
        wrap("if0" ~> expr ~ expr ~ expr) ^^ {case test ~ thenExpr ~ elseExpr => If0(test, thenExpr, elseExpr)} |   
        wrap("rec" ~> wrap(symbol ~ expr) ~ expr) ^^ { 
            case (Id(fname) ~ namedExpr) ~ fstCall => Rec(Id(fname), namedExpr, fstCall) 
        }  |   
        wrap("fun" ~> wrap(symbol) ~ expr) ^^ {case Id(param) ~ body => Fun(Id(param), body)} | 
        wrap(expr ~ expr) ^^ { case ftn ~ arg => App(ftn, arg) }

    def parseAllExpr(input: String): Expr =
        parseAll(expr, input).getOrElse(throw new SimpleException(s"bad syntax: $input"))
    }
    Parser.parseAllExpr(input)
} 

// [contract] interp: Expr, DefrdSub -> ExprValue
// [purpose] 
//  - To evaluate an Abstract Syntax Tree (Expr) within a given environment (ds) and return a value (ExprValue).
// [tests]
//  - interp(parse("{+ 1 2}"), MtSub) == NumV(3)
//  - interp(parse("{with {x 3} {+x x}}"), MtSub) == NumV(6)
//  - interp(parse("{with {y 10} {fun {x} {+ y x}}}"), MtSub) == ClosureV(Id("x"),Add(Id("y"),Id("x")), ASub(Id("y"),NumV(10),MtSub))
//  - interp(parse("{rec {fac {fun {n} {if0 n 1 {* n {fac {- n 1}}}}}} {fac 4}}"), MtSub) == NumV(24)
def interp(expr: Expr, ds: DefrdSub): ExprValue = expr match {
    case Num(n) => NumV(n)
    case Add(l, r) => numAdd(interp(l,ds), interp(r,ds))
    case Sub(l, r) => numSub(interp(l,ds), interp(r,ds))
    case Mul(l,r) => numMul(interp(l,ds), interp(r,ds))
    case Id(s) => lookup(Id(s), ds)
    case Fun(p, b) => ClosureV(p,b,ds)
    case App(ftn, arg) =>
        val f_val = interp(ftn, ds)
        val a_val = interp(arg, ds)
        f_val match {
            case ClosureV(param,body, closure_ds) => interp(body, ASub(param, a_val, closure_ds))
            case _ => throw new SimpleException("Expected a function")
        }
    case If0(testExpr, thenExpr, elseExpr) => 
        if (numzero(interp(testExpr, ds)))
            interp(thenExpr,ds)
        else
            interp(elseExpr, ds)
    case Rec(fname, funExpr, fstCall) =>
        var valueHolder: ExprValue = NumV(220) // L16 'dummy value'
        var newDs = ARecSub(fname, valueHolder, ds)
        valueHolder = interp(funExpr, newDs)
        newDs.valueBox = valueHolder
        interp(fstCall, newDs)
}


// [contract] numOperator: ((Int, Int) => Int) -> (ExprValue, ExprValue) -> ExprValue
// [purpose] 
//  - Takes a higher-order function (op) that accepts two Ints and returns an Int.
//  - Returns a new function that takes two ExprValues and performs the operation.
// [tests]
//  - numOperator(_ + _)(NumV(5), NumV(10)) == NumV(15)
//  - numOperator(_ * _)(NumV(3), NumV(4)) == NumV(12)
//  - numOperator(_ + _)(NumV(1), ClosureV(...)) // Throws SimpleException
def numOperator(op: (Int, Int) => Int): (ExprValue, ExprValue) => ExprValue = {
    case (NumV(x), NumV(y)) => NumV(op(x, y))
    case _ => throw new SimpleException("Expected numerical expressions")
}
val numAdd = numOperator(_ + _) // _+ _ is a short form of Anonymous function (x: Int, y: Int) => x + y
val numSub = numOperator(_ - _) // Anonymous function (x: Int, y: Int) => x - y
val numMul = numOperator(_ * _)

// [contract] numzero: ExprValue -> Boolean
// [purpose] 
//  - Returns true if the input ExprValue is NumV(0), otherwise returns false.
// [tests]
//  - numzero(NumV(0)) == true
//  - numzero(NumV(1)) == false
//  - numzero(NumV(-1)) == false
def numzero(n: ExprValue): Boolean = n match{
    case NumV(x) => x==0
}

// main
@main def run(): Unit = {
    // Test 1: L16 Recursion Example (count 8)
    val codeInConcreteSyntax = "{rec {count {fun {n} {if0 n 0 {+ 1 {count {- n 1}}}}}} {count 8}}"
    val abstracSytaxOfCode = parse(codeInConcreteSyntax)
    println(s"Test 1 (count 8): ${interp(abstracSytaxOfCode, MtSub)}") // Expected: NumV(8)

    // Test 2: L15 Recursion Example (factorial 4)
    val test3 = "{rec {fac {fun {n} {if0 n 1 {* n {fac {- n 1}}}}}} {fac 4}}"
    println(s"Test 2 (fac 4): ${interp(parse(test3), MtSub)}") // Expected: NumV(24)

    // Test 3: L14 FAE Closure/Static Scope Test (Check against lecture material)
    assert(interp(parse("{with {y 10} {fun {x} {+ y x}}}"), MtSub) ==
        ClosureV(Id("x"),Add(Id("y"),Id("x")), ASub(Id("y"),NumV(10),MtSub)))
    
    // Test 4: L14 FAE Basic Operations and Desugaring Test
    assert(interp(parse("3"), MtSub) == NumV(3), "Test failed! interp(parse(\"3\")) == 3")
    assert(interp(parse("{with {x 3} {+x x}}"), MtSub) == NumV(6), "Test failed! interp(parse(\"{with {x 3} {+x x}}\")) == 6")
    assert(interp(parse("{+ {- 3 4} 7}"), MtSub) == NumV(6), "Test failed! interp(parse(\"{+ {- 3 4} 7}\")) == 6")

    println("\nAll tests passed!")
}