from heapq import heappush_max, heappop_max

class Solution:
    def scheduleCourse(self, courses: List[List[int]]) -> int:
        courses.sort(key=lambda x : (x[1], [x[0]]))

        heap = [] # max_heap
        balance_day = 0
        pvs_day = 0

        for duration, day in courses:
            balance_day += (day-pvs_day)
            pvs_day = day

            if duration <= balance_day:
                heappush_max(heap, duration)
                balance_day -= duration
                continue

            if heap and heap[0] > duration:
                if heap[0] + balance_day > duration:
                    balance_day += heappop_max(heap)
                    balance_day -= duration
                    heappush_max(heap, duration)
            
        return len(heap)