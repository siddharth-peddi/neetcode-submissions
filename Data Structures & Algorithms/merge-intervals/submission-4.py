class Solution:
    def merge(self, intervals):
        intervals.sort() # sorting the intervals
        result = [intervals[0]] # add the first interval

        for interval in intervals[1:]: # slicing from after the first one
            if result[-1][1] >= interval[0]: # if the last element in interval is greater you update the merged interval
                result[-1][1] = max(result[-1][1], interval[1]) # max of the two
            else:
                result.append(interval) # if not mergable add the list to the result
        return result