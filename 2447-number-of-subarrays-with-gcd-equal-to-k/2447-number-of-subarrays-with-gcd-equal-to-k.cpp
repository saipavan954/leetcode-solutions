class Solution {
public:
    int subarrayGCD(vector<int>& nums, int k) {
        int n = nums.size();
        int cnt=0;
        for (int i = 0 ; i < n ; i++)
        {
            int gcd1=0;
            for (int j = i ; j < n;j++)
            {
                gcd1=gcd(gcd1,nums[j]);
                if (gcd1==k)
                    cnt++;
            

            }
        }
        return cnt;
        
    }
};