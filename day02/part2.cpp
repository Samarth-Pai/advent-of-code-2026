#include<iostream>
#include<fstream>
#include<map>
#include<algorithm>
#include<string>
using namespace std;

int main(){
    ifstream file("input.txt");
    string line, waypoints = "roygbv";
    getline(file, line);
    auto comp = [&waypoints](const char &a, const char &b){
        if (a == b) return false;
        if(a == 'r')
            return true;
        else if(b == 'r')
            return false;
        else
            return waypoints.find(a) > waypoints.find(b);
    };
    sort(line.begin(), line.end(), comp);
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