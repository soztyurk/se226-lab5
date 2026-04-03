#include <iostream>

using namespace std;

double geometric(int n, double r)
{
    if (n < 0)
    {
        return 0;
    }


    double power = 1;
    for (int i = 0; i < n; i++)
    {
        power = power * r;
    }

    return power + geometric(n - 1, r);
}

int main()
{
    int n;
    double r;

    cout << "Enter number of terms (n): ";
    cin >> n;
    cout << "Enter common ratio (r): ";
    cin >> r;

    double answer = geometric(n, r);

    cout << "Geometric series result = " << answer << endl;

    return 0;
}