#include <iostream>

int five(){
    return 5;
}

int main(){
    int a{ 2 };             // initialize variable a with literal value 2
    int b{ 2 + 3 };         // initialize variable b with computed value 5
    int c{ (2 * 3) + 4 };   // initialize variable c with computed value 10
    int d{ b };             // initialize variable d with variable value 5
    int e{ five() };        // initialize variable e with function return value 5

    std::cout <<  "============================\n";

    std::cout << 2 + 3 << '\n';

	int x{ 6 };
	int y{ x - 2 }; // 6 - 2
	std::cout << y << '\n';

	int z{}; // 0
	z = x;
	std::cout << z * x << '\n'; // 6 * 6

	return 0;
}
