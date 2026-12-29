#include <iostream>

void doPrint()
{
    std::cout << "In doPrint()\n";
}

void printValue(int x)
{
    std::cout << x << '\n';
}

int add(int x, int y)
{
    return x + y;
}

int multiply(int z, int w){
    return z *  w;
}

int main()
{
    doPrint();
    
    printValue(4);

    int num1{2};
    int num2{3};
    std::cout << add(num1, num2) << '\n';
}


void doIt(int x)
{
    int y{ 4 };
    std::cout << "doIt: x = " << x << " y = " << y << '\n';

    x = 3;
    std::cout << "doIt: x = " << x << " y = " << y << '\n';
}

int main()
{
    int x{ 1 };
    int y{ 2 };

    std::cout << "main: x = " << x << " y = " << y << '\n'; // 1 2

    doIt(x);     // 1 4
                // 3 4

    std::cout << "main: x = " << x << " y = " << y << '\n'; //  1 2

    return 0;
}
