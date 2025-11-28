import $ivy.`org.scala-lang.modules::scala-parser-combinators:2.1.1`
import scala.util.parsing.combinator._

// Define SimpleException
case class SimpleException(message: String) extends RuntimeException(message)

trait Expr
case class Num(num: Int) extends Expr
case class Add(left: Expr, right: Expr) extends Expr
case class Sub(left: Expr, right: Expr) extends Expr

def parse(input: String): Expr = {
  object Parser extends RegexParsers {
    def int: Parser[Int] = """\d+""".r ^^ { _.toInt }
    def wrap[T](parser: Parser[T]): Parser[T] = "{" ~> parser <~ "}"

    lazy val expr: Parser[Expr] =
      int ^^ { case n => Num(n) } |
      wrap("+" ~> expr ~ expr) ^^ { case l ~ r => Add(l, r) } |
      wrap("-" ~> expr ~ expr) ^^ { case l ~ r => Sub(l, r) }

    def parseAllExpr(input: String): Expr =
      parseAll(expr, input).getOrElse(throw new SimpleException(s"bad syntax: $input"))
  }
  Parser.parseAllExpr(input)
}

// [Contract] interp : Expr => Int
// [Purpose] consumes an AE and compute the corresponding number.
def interp(expr: Expr): Int = expr match {
    case Num(n) => n
    case Add(l, r) => interp(l) + interp(r)
    case Sub(l, r) => interp(l) - interp(r)
}

// main
@main def run(): Unit = {
  val codeInConcreteSyntax=   "{+ 3 {- 8 2}}"  
  val abstracSytaxOfCode = parse(codeInConcreteSyntax) 
  println(interp(abstracSytaxOfCode ))    

  assert(interp(parse("3")) == 3, "Test failed! interp(parse(\"3\")) == 3")
  assert(interp(parse("{+ 3 4}")) == 7, "Test failed! interp(parse(\"{+ 3 4}\")) == 7")
  assert(interp(parse("{+ {- 3 4} 7}")) == 6, "Test failed! interp(parse(\"{+ {- 3 4} 7}\")) == 6")
}