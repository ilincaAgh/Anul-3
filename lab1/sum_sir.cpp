#include <iostream>
using namespace std;

int main(){
    int n, i, sum, nr;
    cin>>n;
    sum=0;
    i=0;
    while (i<n){
        cin>>nr;
        sum+=nr;
        i++;
    }
    cout<<sum;
}