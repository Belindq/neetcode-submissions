class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # edge case if numcourse is less or greater than len of prereq... 
        # prereq is like the edge relationships between the nodes
        # for numin every numcourses is the nodes we have. need to verify that each edge is vlaid and directed (in one direction only) -> no loops
        #edges are backwards,b->a
        queue=deque()
        prereq = defaultdict(list)
        
        for edge in prerequisites:
            seen= set()
            a,b = edge
            if a==b:
                return False
            queue.append(a)
            while queue:
                req = queue.popleft()
                
                if b in prereq[req]:
                    return False
                for x in prereq[req]:
                    if x not in seen:
                        queue.append(x)
                        seen.add(x)
                
            prereq[b].append(a)
        print(prereq)
        return True

        