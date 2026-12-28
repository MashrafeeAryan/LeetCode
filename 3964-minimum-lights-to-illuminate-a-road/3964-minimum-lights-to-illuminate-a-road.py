class Solution:
    def minLights(self, lights: list[int]) -> int:
        """         
        U:

        P:
        a set of all visible positions
        when we loop through light:
        but whenwe encounter v>0
        we say from max(0, 3-2) 1]
``      [0,0,0,0]
        [1,x+1, 1]

        I
        R
        E:


        """
        n = len(lights)
        diff_arr = [0] * (n+1)
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i-v)
                right = min(n-1, i+v)
                diff_arr[left]+=1
                diff_arr[right+1]-=1
        
        lit_lights = [0]*n
        curr_sum = 0
        for i in range(len(diff_arr)-1):
            curr_sum += diff_arr[i]
            lit_lights[i] = curr_sum
        # 0 means unlit
        # +1 means lit

        min_lights = 0
        x=0
        while x < len(lit_lights):
            if lit_lights[x] == 0 :
                min_lights+=1
                x+=3
            else:
                x+=1
        return min_lights



