#include<iostream>
#include<fstream>
#include<map>
using namespace std;

int main(){
    ifstream file("input.txt");
    string line, waypoints = "roygbv";
    getline(file, line);
    int ans = 0, ind = 0, nextInd;
    for(char c: line){
        nextInd = waypoints.find(c);
        if(nextInd == ind)
            ans += 6;
        else 
            ans += ((nextInd - ind) % 6 + 6 ) % 6;
        ind = nextInd;
    }
    cout<<ans<<endl;
}