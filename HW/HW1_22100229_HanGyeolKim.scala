// Problem 1
// Solved MySelf : Y 
// Time Taken : 5 min

// [contract] dollarToWon : Int -> Int
// [purpose] convert dollar to won (1 dollar : 1393 won)
// [tests] dollarToWon(4) => 5572
//         dollartoWon(1293) => 1,801,149
def dollarToWon(dollar:Int): Int ={1393 * dollar}

// Problem 2
// Solved MySelf : Y
// Time Taken : 15 min

// [contract] Max : (Int, Int) -> Int
// [purpose] Max ; find the max of two integers.
// [tests] Max(3, 7) => 7
//         Max(10, 2) => 10
def Max(a:Int, b:Int): Int = {
    if(a>=b) a else b 
}
// [contract] maxOfThreeIntegers : (Int, Int, Int) -> Int
// [purpose] maxOfThreeIntegers ; find the max value among three integer values
// [tests] maxOfThreeIntegers(1, 2, 3) => 3
//         maxOfThreeIntegers(1000, 22341, 823) => 22341
def maxOfThreeIntegers(a: Int, b:Int , c:Int): Int = {
    Max(a,Max(b,c))
}

// Probelm 3
// Solved MySelf : Y
// Time Taken : 3 min

// [contract] volumeCuboid : (Int, Int, Int) -> BigInt
// [purpose] calculate the volume of cuboid given height, breadth, length
// [tests] volumeCuboid(2,3,5) => 30
//         volumeCuboid(10,30,50) => 15000
def volumeCuboid(h:Int, b:Int, l:Int): BigInt = h*b*l 

// probelm 4
// Solved MySelf : Y
// Time Taken : 10 min

// [contract] gcd : (Int, Int) -> Int
// [purpose] find the gcd from the two integer values
// [tests] gcd(2,3) => 1
//         gcd(932, 4) => 4
def gcd(a:Int, b:Int): Int = {
    if (b==0) return a
    gcd(b,a%b)
}

// problem 5
// Solved MySelf : N 
// Note: The factorial optimization (tail recursion) part was referenced from the textbook.
// Time Taken : 45min

// [contract] factorial : (BigInt, BigInt) -> BigInt
// [purpose] calculate the factorial operate n! = n*(n-1)*...*1
//           factorial calculation can be over integer representation. so use BigInt
// [tests] factorial(0,1) => 1
//         factorial(4,1) => 24
def factorial(n: BigInt, inter:BigInt): BigInt = {
    if (n <= 0)
        inter
    else
        // Store the accumulated product in 'inter' and continue recursion
        factorial(n - 1, inter * n)
}
// [contract] combination : (Int, Int) -> BigInt
// [purpose] return the number of combination n_C_k
//           if n < k -> 0 because it is impossible in math 
// [tests] combination(5,2) => 10
//         combination(12, 5) => 4

def combination(n: BigInt , k:BigInt) : BigInt = {
    if(n<k) 0 else factorial(n,1) / (factorial(k,1) * factorial(n-k,1))
}

// probelm 6
// Solved MySelf : Y
// Time Taken : 30 min
trait Vehicle
case class Bicycle(wheels:Int) extends Vehicle
case class Car(wheels: Int, windows: Int) extends Vehicle
case class Airplane(wheels: Int, windows: Int, engines:Int) extends Vehicle

// [contract] vehicleTax : (Vechicle, Int,Int,Int) -> Int
// [purpose] Calculates total tax for a Vehicle using per-wheel, per-window, and per-engine tax rates.
// [tests] vehicleTax(Bicycle(2), 100, 200, 300) == 200
//         vehicleTax(Car(4, 2), 50, 100, 0) == 400
def vehicleTax(v: Vehicle, wheelsTax:Int, windowsTax:Int, enginesTax:Int):Int= v match{
    case Bicycle(wheels) => wheels*wheelsTax
    case Car(wheels,windows) => wheelsTax*wheels + windows*windowsTax
    case Airplane(wheels, windows, engines) => wheelsTax * wheels + windowsTax * windows + enginesTax * engines
}
// [contract] isVehicleSafe : (Vehicle) -> String
// [purpose] Returns "safe" if the Vehicle meets safety standards, otherwise "unsafe".
//           Standard :  For a Bicycle, wheels <  4. 
//                       For a Car, wheels > 3, windows must > 2. 
//                       For an Airplane, wheels > 2, windows > 10, engines > 1
// [tests] isVehicleSafe(Bicycle(2)) == "safe"
//         isVehicleSafe(Car(4, 2)) == "unsafe"
//         isVehicleSafe(Airplane(3, 15, 2)) == "safe"

def isVehicleSafe(v:Vehicle): String = v match{
    case Bicycle(wheels) if wheels >= 4 => "unsafe"
    case Car(wheels,windows) if (wheels <= 3 || windows <= 2) => "unsafe"
    case Airplane(wheels, windows, engines) if (wheels <=2 || windows <= 10 || engines <= 1) => "unsafe"
    case _ => "safe"
}


// problem 7
// Solved MySelf : N
// Note: I was not familiar with the usage of the map function, so I referred to ChatGPT for help in understanding how to use it in Scala.
// Time Taken : 10 min

// [contract] nameAlphabet : List -> List
// [purpose] Given a list of alphabet characters, returns a list of names based on the character
//           maps 'a' to "alice", 'c' to "cherry", 'j' to "jc", 'k' to "kate", others to "unnamed".
// [tests] nameAlphabet(List('a', 'b', 'c')) => List("alice", "unnamed", "cherry")
//         nameAlphabet(List('c', 'c', 'a')) => List("cherry", "cherry", "alice")

def nameAlphabet(chars: List[Char]): List[String] = {
    chars.map {
        case 'a' => "alice"
        case 'c' => "cherry"
        case 'j' => "jc"
        case 'k' => "kate"
        case _   => "unnamed"
    }
}


// problem 8
// Solved MySelf : N
// Referenced blog posts about the List member function 'map' and its usage.
// reference#1 : https://medium.com/@mallikakulkarni/functional-programming-in-scala-2-the-map-function-f9b9ee17d495
// reference#2 : https://www.scala-lang.org/api/current/scala/collection/immutable/List.html
// Time Taken : 50 min

// [contract] updateName : (String, String, List) -> List
// [purpose] Replace all occurrences of oldName with newName in the given list of strings.
// [tests] updateName("cherry", "claire", List("jc", "cherry", "kate")) => List("jc", "claire", "kate")
//         updateName("alice", "amy", List("alice", "jc", "alice", "kate")) => List("amy", "jc", "amy", "kate")

def updateName(oldName:String, newName:String, names:List[String]):List[String]={
    names.map(x => if (x== oldName) newName else x
    )
}

@main def run(): Unit={
    // Problem 1 test cases
    assert(dollarToWon(4) == 5572, "Test failed : dollarToWon(4)")
    assert(dollarToWon(1293) == 1801149, "Test failed : dollarToWon(1293)")
    
    // Problem 2 test cases
    assert(maxOfThreeIntegers(1, 2, 3) == 3, "Test failed: maxOfThreeIntegers(1, 2, 3)")
    assert(maxOfThreeIntegers(1000, 22341, 823) == 22341, "Test failed: maxOfThreeIntegers(1000, 22341, 823)")

    // Problem 3 test cases
    assert(volumeCuboid(2, 3, 5) == 30, "Test failed: volumeCuboid(2, 3, 5)")
    assert(volumeCuboid(10, 30, 50) == 15000, "Test failed: volumeCuboid(10, 30, 50)")

    // Problem 4 test cases
    assert(gcd(2, 3) == 1, "Test failed: gcd(2, 3)")
    assert(gcd(932, 4) == 4, "Test failed: gcd(932, 4)")

    // Problem 5 test cases
    assert(combination(5, 2) == 10, "Test failed: combination(5, 2)")
    assert(combination(12, 5) == 792, "Test failed: combination(12, 5)")

    // Problem 6 test cases
    // Problem 6-b
    assert(vehicleTax(Bicycle(2), 100, 200, 300) == 200, "Test failed: vehicleTax(Bicycle(2), 100, 200, 300)")
    assert(vehicleTax(Car(4, 2), 50, 100, 0) == 400, "Test failed: vehicleTax(Car(4, 2), 50, 100, 0)")

    // Problem 6-c
    assert(isVehicleSafe(Bicycle(2)) == "safe", "Test failed: isVehicleSafe(Bicycle(2))")
    assert(isVehicleSafe(Car(4, 2)) == "unsafe", "Test failed: isVehicleSafe(Car(4, 2))")
    assert(isVehicleSafe(Airplane(3, 15, 2)) == "safe", "Test failed: isVehicleSafe(Airplane(3, 15, 2))")
    
    // Problem 7
    assert(nameAlphabet(List('a', 'b', 'c')) == List("alice", "unnamed", "cherry"), "Test failed: nameAlphabet(List('a', 'b', 'c'))")
    assert(nameAlphabet(List('c', 'c', 'a')) == List("cherry", "cherry", "alice"), "Test failed: nameAlphabet(List('c', 'c', 'a'))")

    // Problem 8
    assert(updateName("cherry", "claire", List("jc", "cherry", "kate")) == List("jc", "claire", "kate"), "Test failed: updateName(cherry, claire, ...)")
    assert(updateName("alice", "amy", List("alice", "jc", "alice", "kate")) == List("amy", "jc", "amy", "kate"), "Test failed: updateName(alice, amy, ...)")
}