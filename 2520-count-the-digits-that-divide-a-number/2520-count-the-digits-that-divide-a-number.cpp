class Solution {
public:
    int countDigits(int num) {
        int cnt=0;
        int temp=num;
        while (num>0)
        {
            int r = num%10;
            if (temp%r==0)
            {
                cnt++;
            }
            num/=10;

        }
        return cnt;

        
    }
};