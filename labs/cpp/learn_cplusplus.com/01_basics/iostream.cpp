#include <iostream>

int main()
{
    std::cout << "Hello world!" << std::endl;
    std::cout << 4 << std::endl;

    std::cout << "hello " << "from " << "the other side." << std::endl;

    int x{ 5 };
    std::cout << "x is equal to: " << x << '\n'; // single quoted (by itself) (conventional)
    std::cout << "Yep." << "\n";                 // double quoted (by itself) (unconventional but okay)
    std::cout << "And that's all, folks!\n";     // between double quotes in existing text (conventional)

    std::cout << "Enter a number: ";

    int y{};
    std::cin >> y;

    std::cout << "You entered " << y << '\n';

    std::cout << "++++++++++++++++++++++++++++\n";

    std::cout << "Enter two numbers separated by a space: ";

    int num1{};
    int num2{};
    std::cin >> num1 >> num2;

    std::cout << "You entered " << num1 << " and " << num2 << '\n';

    return 0;
}
