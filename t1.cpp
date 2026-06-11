#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e5+5;
vector<int> e[N];
signed main()
{
    int n,m;
    cin>>n>>m;
    while(m--)
    {
        int a,b;
        cin>>a>>b;
        cout<<a<<" "<<b<<endl;
        cout<<min(a,b);
    }
    return 0;
}