class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        # 注意到，开关2,3控制的灯间隔为2，而开关4控制的灯间隔为3，因此无论如何最终得到的灯的结果一定以6为周期，也就意味着所有灯的不同可能状态实际上就对应着前6个灯的不同可能状态。
        # 设开关1,2,3,4分别按动了a,b,c,d次，那么对于前6个灯分别分析按动次数，可以得到：
        #   1:a+c+d; 2:a+b; 3:a+c; 4:a+b+d; 5:a+c; 6:a+b.
        # 不难发现其实5和6的状态与3和2的状态分别对应相同，因此问题就转化为求前4个灯的不同可能状态；
        # 同时，1和3的状态是否相同决定了d是奇还是偶，而且d的不同奇偶性可以在2的状态的基础上直接决定4的状态，也就意味着前三个灯的状态可以直接决定4的状态，因此问题就进一步转化为求前3个灯的不同可能状态。
        # 前三个灯的状态就可以直接手推了，将n分为三种情况，在presses>0时不难发现以下规律：
        #   当n=1时，无论如何答案都是2；
        #   当n=2时，如果presses=1，答案就是3；如果presses>=2，答案就是4；
        #   当n=3时，如果presses=1，答案就是4；如果presses=2，答案就是7；如果presses>=3，答案就是8。
        # 因此直接按照如上规律返回答案即可。
        if presses == 0:
            return 1
        
        if n == 1:
            return 2
        if n == 2:
            return 3 if presses == 1 else 4
        return 4 if presses == 1 else (7 if presses == 2 else 8)

if __name__ == "__main__":
    s = Solution()
    n = 1
    presses = 1
    print(s.flipLights(n, presses))
