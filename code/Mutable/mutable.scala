import $ivy.`org.scala-lang.modules::scala-parser-combinators:2.1.1`
import scala.util.parsing.combinator._

class ExprValue
case class NumV(n: Int) extends ExprValue
case class ClosureV(param: Id, body: Expr, ds: DefrdSub) extends ExprValue
case class RefCloV(param: Id, body : Expr, ds: DefrdSub) extends ExprValue
case class BoxV(add:Int) extends ExprValue

trait DefrdSub
case object MtSub extends DefrdSub
case class Asub(name: Id, address: Int, saved: DefrdSub) extends DefrdSub

trait Store
case object MtSto extends Store
case class ASto(add : Int, vlaue: ExprValue, rest: Store) extedns Store

trait Expr
case class Num(n: Int) extends Expr
case class Add(lhs: Expr, rhs: Expr) extends Expr
case class Sub(lhs: Expr, rhs: Expr) extends Expr
case class Id(name: String) extends Expr
case class Fun(param: Id, body: Expr) extends Expr
case class App(ftn: Expr, arg: Expr) extends Expr
case class Newbox(v: Expr) extends Expr
case class Setbox(bn: Expr, v: Expr) extends Expr
case class Openbox(bn: Expr) extends Expr
case class Seqn(ex1: Expr, ex2: Expr) extends Expr

trait ValueStore
case class vs(value:ExprValue, store:Store) extends ValueStore

def numOperator(op: (Int, Int) => Int): (ExprValue, ExprValue) => ExprValue = {
    case (NumV(x), NumV(y)) => NumV(op(x, y))
    case _ => throw new SimpleException("Expected numerical expressions")
}
val numAdd = numOperator(_ + _) // _+ _ is a short form of Anonymous function (x: Int, y: Int) => x + y
val numSub = numOperator(_ - _) // Anonymous function (x: Int, y: Int) => x - y

// {with {id expr1} expr2} -> desugaring
// App(Fun(ID,Expr1),Expr2)

def interp(expr: Expr, ds: DefrdSub, st: Store): ValueStore = expr match {
    case Num(n) => vs(NumV(n),st)
    case Add(l, r) => interp(l,ds,st) match {
        case vs(l_value, l_store) => interp(r, ds, l_store) match {
            case vs(r_value, r_store) => vs(numAdd(l_value, r_value),r_store)
        }
    }
    case Sub(l, r) => interp(l, ds, st) match {
        case vs(l_value, l_store) => interp(r, ds, l_store) match {
            case vs(r_value, r_store) => vs(numSub(l_value, r_value), r_store)
        }
    }
    case Id(s) => vs(storeLookUp(lookUp(s,ds),st),st)
    case Newbox(v) => interp(v,ds, st) match {
        vs(v1, st1) => 
            val newAddress = malloc(st1)
            vs(BoxV(newAddress), ASto(newAddress,v1,st1))
    }
    case Openbox(bx_epr) => interp(bx_epr, ds, st) match {
        case vs(bx_val, st1) => bx_val match {
            case BoxV(bx_addr) => vs(storeLookUp(bx_addr, st1),st1)
        }
    }
    case Setbox(bn, v) => 
    case Seqn(e1,e2) =>
    // BMFAE 
    case SetVar(id, valExpr) => interp(valExpr, ds, st) match {
        val a = lookUp(id,ds) // id's address -> a
        vs(v,st) => vs(v, ASto(a,v,st))
    }
    case Fun(param, body) => vs(ClosureV(param,body,ds),st)
    case App(ftn, arg) => interp(ftn,ds,st) match {
        case vs(f_val, f_st) => interp(arg, ds, f_st) match {
            case vs(a_val, a_st) => 
                val newAdd = malloc(a_st) // call by value
                f_val match {
                    case ClosureV(param, body, ds) => interp(body,Asub(param,newAdd,a_st),ASto(newAdd, a_val, a_st))
                }
        }
    }
}

def  lookUp(name:Id, ds:DefrdSub):Int = ds match{
    case MtSub => throw new SimpleException(s"Free Identifiers")
    case Asub(i, addr, rest) => if(i == name) addr else lookUp(name, rest)
}
def storeLookUp(address:Int, st:Store):ExprValue = st match {
    case MtSto => throw new SimpleException("errors")
    case ASto(adr, v, rest) => if(adr == address) v else storeLookUp(address,rest)
}