#include<fstream>
#include<iostream>
#include<unordered_map>
#include<vector>
#include<queue>
#include<string>
using namespace std;
int main(){
    unordered_map<int, int> mappa;
    ifstream file("input.txt");
    string line;
    while(getline(file, line)){
        mappa[stoi(line)]++;
    }
    auto cmp = [&mappa](const int &a, const int &b){
        return mappa[a] > mappa[b];
    };
    priority_queue<int, vector<int>, decltype(cmp)> pq(cmp);
    for(auto [id, freq]: mappa){
        pq.push(id);
        if(pq.size() > 3)
            pq.pop();
    }
    long long ans = pq.top(); pq.pop();
    ans *= pq.top(); pq.pop();
    ans *= pq.top();
    cout<<ans<<endl;
    return 0;
}