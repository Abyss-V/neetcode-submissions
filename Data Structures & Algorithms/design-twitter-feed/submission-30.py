class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.followers = defaultdict(set)
        self.timestamp = 1

    def postTweet(self, userId: int, tweetId: int) -> None:
    
       
        self.tweets[userId].append(((self.timestamp*-1),-tweetId))
        self.timestamp += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        minheap = []
        res = []
        self.followers[userId].add(userId)
        for followeeId in self.followers[userId]:
            if followeeId in self.tweets:
                index = len(self.tweets[followeeId]) - 1
                c , tweetId = self.tweets[followeeId][index] 
                heapq.heappush(minheap,[c,tweetId,followeeId,index - 1])
        while minheap and len(res) < 10:
            c,tweetId,followeeId,index = heapq.heappop(minheap)
            res.append(-tweetId)
            if index >=0:
                c , tweetId = self.tweets[followeeId][index] 
                heapq.heappush(minheap,[c,tweetId,followeeId,index - 1])
        return res
    def follow(self, followerId: int, followeeId: int) -> None:
        if followeeId not in self.followers[followerId]:
            self.followers[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followers[followerId]:
            self.followers[followerId].remove(followeeId)


# Time:
# __init__: O(1)
# postTweet: O(1) amortized
# getNewsFeed: O(nlogn)
# follow: O(1) average
# unfollow: O(1) average

# Total space: O(N*m + N*M)