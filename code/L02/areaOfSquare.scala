// [Contract] areaOfSquare: Int -> Int 
// [Purpose] to compute the area of a square   
// [Test] areaOfSquare(5) should produce 25 
def areaOfSquare(a:Int) = a * a

@main def runAreaCalculator(): Unit = {
  println("areaOfSquare(5) returns " + areaOfSquare(5))
  assert(areaOfSquare(5) == 25, "Test failed for areaOfSquare(5)")

  println("areaOfSquare(3) returns " + areaOfSquare(3))
  assert(areaOfSquare(3) == 9, "Test failed for areaOfSquare(3)")
}