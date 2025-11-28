
//[contract] interestRate : Double = Double
//[purpose] to determine the interest rate for the given amount
// [Tests] test1: interestRate(1000) => 0.040
//         test2: interestRate(2000) => 0.045

def interestRate(amout:Double): Double = amount match{
    case x if x <= 1000 => 0.040 // x is local variable in this case.
    case x if x <= 5000 => 0.045
    case x if x > 5000 => 0.050
}


@main def run(): Unit {
    assert(interestRate(1000) == 0.040,"Test failed for interestRate(1000). Expected 0.040 but actual result is wrong")
    assert(interestRate(2000) == 0.045,"Test failed for interestRate(2000). Expected 0.045 but actual result is wrong")
}