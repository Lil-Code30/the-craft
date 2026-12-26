#include <iostream>

int main()
{
    // double width;
    int x;
    int y, z;

    int height {5};

    int width = 5;

    std::cout << width;

    width = 7;

    std::cout << width;

    int a;         // default-initialization (no initializer)

    // Traditional initialization forms:
    int b = 5;     // copy-initialization (initial value after equals sign)
    int c ( 6 );   // direct-initialization (initial value in parenthesis)

    // Modern initialization forms (preferred):
    int d { 7 };   // direct-list-initialization (initial value in braces)
    int dd = {6}; //  copy-list-initialization
    int e {};      // value-initialization (empty braces)

    // The [[maybe_unused]] attribute

    [[maybe_unused]] double pi {3.14159}; // the compiler will not complain if pi is unused

    return 0;
}
