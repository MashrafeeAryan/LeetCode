class Solution:
    def compress(self, chars: list[str]) -> int:
        """
        U: 
        input:
        chars: string
        output: len(chars)#debatble
        P:
        if len(chars) == 1:
            return 1
        write = 1# start of a group+1
        read

        """
        if len(chars) == 1:
            return 1
        write = 0
        group = chars[0]
        count = 0
        for read in range(len(chars)):
            if chars[read] == group:
                count+=1
            elif count == 1:
                chars[write] = group
                write+=1
                group = chars[read]
                count = 1             
               
            elif count > 1:
                chars[write]=group
                write+=1
                count = str(count)
                for num in count:
                    chars[write] = num
                    write+=1
                group = chars[read]
                count = 1

        if count == 1:
                chars[write] = group
                write+=1
        else:
            chars[write]=group
            write+=1
            count = str(count)
            for num in count:
                chars[write] = num
                write+=1
        return write