#include <iostream>
using namespace std;
int main(){
    int a, b, aux;
    cin>>a>>b;
    
    if (a <b){
        aux = a;
        a = b;
        b = aux;
    }
    while (b){
        aux = a % b;
        a = b;
        b = aux;
    }
    cout<<a;
}