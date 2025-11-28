// Solve My Self : Y
// Reference : LectureSlide<First-Class-Function>
//           : submitted code (HW2)
//[Time] 70min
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
case class Id(name: String) extends Expr
case class Fun(param: Id, body: Expr) extends Expr
case class App(ftn: Expr, arg: Expr) extends Expr

// for Deferring Substitution
trait DefrdSub
case object MtSub extends DefrdSub
case class ASub(name: Id, value: ExprValue, saved: DefrdSub) extends DefrdSub

// [Contract] lookup: Id, DefrdSub -> ExprValue
// [Purpose] 
//  - To find the value (ExprValue) bound to a given identifier (name) in the environment (ds).
// [Tests]
//  - lookup(Id("x"), ASub(Id("x"), NumV(10), MtSub)) == NumV(10)
//  - lookup(Id("y"), ASub(Id("x"), NumV(10), ASub(Id("y"), NumV(20), MtSub))) == NumV(20)
def lookup(name: Id, ds: DefrdSub): ExprValue = ds match {
    case MtSub => throw new SimpleException(s"Free Identfier: $name")
    case ASub(i,v,saved) => if (i==name) v else lookup(name, saved)
}

// [Contract] parse: String -> Expr
// [Purpose] 
//  - To convert an S-expression string (Concrete Syntax) into an Abstract Syntax Tree (Expr).
// [Tests]
//  - parse("5") == Num(5)
//  - parse("{+ 1 2}") == Add(Num(1), Num(2))
//  - parse("{with {x 5} {+ x x}}") == App(Fun(Id("x"), Add(Id("x"), Id("x"))), Num(5))
//  - parse("{{fun {y} y} 10}") == App(Fun(Id("y"), Id("y")), Num(10))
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
        wrap("with" ~> wrap(symbol ~ expr) ~ expr) ^^ {case (Id(name) ~ value) ~ body 
             => App(Fun(Id(name), body), value)} |   
        wrap("fun" ~> wrap(symbol) ~ expr) ^^ {case Id(param) ~ body => Fun(Id(param), body)} | 
        wrap(expr ~ expr) ^^ { case ftn ~ arg => App(ftn, arg) }

    def parseAllExpr(input: String): Expr =
        parseAll(expr, input).getOrElse(throw new SimpleException(s"bad syntax: $input"))
    }
    Parser.parseAllExpr(input)
} 

// [Contract] interp: Expr, DefrdSub -> ExprValue
// [Purpose] 
//  - To evaluate an Abstract Syntax Tree (Expr) within a given environment (ds) and return a value (ExprValue).
// [Tests]
//  - interp(parse("3"), MtSub) == NumV(3)
//  - interp(parse("{+ 1 2}"), MtSub) == NumV(3)
//  - interp(parse("{with {x 3} {+ x x}}"), MtSub) == NumV(6)
//  - interp(parse("{{fun {x} {+ x 1}} 5}"), MtSub) == NumV(6)
//  - interp(parse("{with {x 3} {with {f {fun {y} {+ x y}}} {with {x 5} {f 4}}}}"), MtSub) == NumV(7)
def interp(expr: Expr, ds: DefrdSub): ExprValue = expr match {
    case Num(n) => NumV(n)
    case Add(l, r) => numAdd(interp(l,ds), interp(r,ds))
    case Sub(l, r) => numSub(interp(l,ds), interp(r,ds))
    case Id(s) => lookup(Id(s), ds)
    case Fun(p, b) => ClosureV(p,b,ds)
    case App(ftn, arg) =>
        val f_val = interp(ftn, ds)
        val a_val = interp(arg, ds)

        f_val match {
            case ClosureV(param,body, closure_ds) => interp(body, ASub(param, a_val, closure_ds))
            case _ => throw new SimpleException("Expected a function")
        }
}

// [Contract] numOperator: ((Int, Int) => Int) -> ((ExprValue, ExprValue) => ExprValue)
// [Purpose] 
//  - A higher-order function that takes a numeric operator (op) of type (Int, Int) => Int.
//  - Returns a new function of type (ExprValue, ExprValue) => ExprValue.
// [Tests]
//  - numAdd(NumV(5), NumV(10)) == NumV(15)
//  - numSub(NumV(10), NumV(3)) == NumV(7)
def numOperator(op: (Int, Int) => Int): (ExprValue, ExprValue) => ExprValue = {
    case (NumV(x), NumV(y)) => NumV(op(x, y))
    case _ => throw new SimpleException("Expected numerical expressions")
}
val numAdd = numOperator(_ + _) // _+ _ is a short form of Anonymous function (x: Int, y: Int) => x + y
val numSub = numOperator(_ - _) // Anonymous function (x: Int, y: Int) => x - y


// main
@main def run(): Unit = {

    // --- lookup test
    val env1 = ASub(Id("x"), NumV(10), MtSub)
    assert(lookup(Id("x"), env1) == NumV(10))
    assert(lookup(Id("y"), ASub(Id("x"), NumV(10), ASub(Id("y"), NumV(20), MtSub))) == NumV(20))
    // --- numOperator tests
    assert(numAdd(NumV(5), NumV(10)) == NumV(15))
    assert(numSub(NumV(10), NumV(3)) == NumV(7))

    // --- parse tests
    assert(parse("5") == Num(5))
    assert(parse("{+ 1 2}") == Add(Num(1), Num(2)))
    assert(parse("{with {x 5} {+ x x}}") == App(Fun(Id("x"), Add(Id("x"), Id("x"))), Num(5)))
    assert(parse("{{fun {y} y} 10}") == App(Fun(Id("y"), Id("y")), Num(10)))

   // --- interp tests
    assert(interp(parse("3"), MtSub) == NumV(3))
    assert(interp(parse("{+ 1 2}"), MtSub) == NumV(3))
    assert(interp(parse("{with {x 3} {+ x x}}"), MtSub) == NumV(6))
    assert(interp(parse("{{fun {x} {+ x 1}} 5}"), MtSub) == NumV(6))
    assert(interp(parse("{with {y 10} {fun {x} {+ y x}}}"), MtSub) ==
        ClosureV(Id("x"), Add(Id("y"), Id("x")), ASub(Id("y"), NumV(10), MtSub))
    )
}