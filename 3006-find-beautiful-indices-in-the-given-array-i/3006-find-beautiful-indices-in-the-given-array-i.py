class Solution:
    def beautifulIndices(self, s: str, a: str, b: str, k: int) -> List[int]:
        #
        # i_indices
        # b_indices

        def kmp(needle):
            # lps tells me where in pather to resume after a mismatch so i dont recheck characters
            result = []
            lps = [0] * len(needle)
            prevLPS, i = 0, 1

            while i < len(needle):
                if needle[i] == needle[prevLPS]:
                    lps[i] = prevLPS+1
                    prevLPS+=1
                    i+=1
                elif prevLPS == 0:
                    lps[i] = 0
                    i+=1
                else:
                    prevLPS = lps[prevLPS-1]
            
            i = 0
            j =0
            while i < len(s):
                if s[i] == needle[j]:
                    i+=1
                    j+=1
                else:
                    if j == 0:
                        i+=1
                    else:
                        j = lps[j-1]
                if j == len(needle):
                    result.append(i-len(needle))
                    j = lps[j-1]
            return result
        
        i_indices = kmp(a)
        j_indices = kmp(b)

        if not i_indices or not j_indices:
            return []

        final_result = []
        for i in i_indices:
            left, right = 0, len(j_indices)-1
            while left <=right:
                mid = (left+right)//2

                if j_indices[mid] > i + k:
                    right = mid -1
                elif j_indices[mid] < i - k:
                    left = mid + 1
                else:
                    final_result.append(i)
                    break
        return final_result