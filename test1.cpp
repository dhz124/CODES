#include<bits/stdc++.h>
#define int long long
using namespace std;
signed main()
{
    string s;
    cin>>s;
    int n;
    cin>>n;
    for(int i=n;i<s.size()-n;i++) cout<<s[i];
    cout<<s;
    return 0;
}