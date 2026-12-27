from typing import List
from collections import defaultdict

class Solution:
    def subdomainVisits(self, cpdomains: List[str]) -> List[str]:
        domain_count = defaultdict(int)
        for domains in cpdomains:
            rep = 0
            for char in range(len(domains)):
                if domains[char] == " ":
                    rep = int(domains[0:char])
                    break

            for idx in range(len(domains)-1, char, -1):
                if domains[idx] == ".":
                    key = domains[idx+1:len(domains)]
                    domain_count[key] += rep
            key = domains[char+1:len(domains)]
            domain_count[key] += rep
        
        result = []
        for domain, rep in domain_count.items():
            result.append(f"{rep} {domain}")
        
        return result
