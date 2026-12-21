class Twitter:

    def __init__(self):
        self.users = {}
        self.tweetCnt = 1

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.users:
            self.users[userId] = {
                "tweets": [[self.tweetCnt, tweetId]],
                "follows": set()
            }
        else:
            self.users[userId]["tweets"].append([self.tweetCnt,tweetId])
        self.tweetCnt += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        tweets = []
        res = []

        if userId not in self.users:
            return []
        
        for i in self.users[userId]["follows"]:
            tweets += self.users[i]["tweets"]

        tweets += self.users[userId]["tweets"]

        # print(tweets)
        tweets = [[-i[0], i[1]] for i in tweets]
        # print("aa",tweets)
        # print(tweets)

        heapq.heapify(tweets)
        
        counter = 0

        while counter < 10 and tweets:
            res.append(heapq.heappop(tweets)[1])
            counter += 1

        return res



    def follow(self, followerId: int, followeeId: int) -> None:
        if not followerId in self.users:
            self.users[followerId] = {
                "tweets": [],
                "follows": {followeeId}
            }
        # else:
            # self.users[followerId]["follows"] = {followeeId}
            # self.users[followerId]["tweets"] = []
        else:
            self.users[followerId]["follows"].add(followeeId)

        # print(self.users)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.users and followeeId in self.users[followerId]["follows"]:
            self.users[followerId]["follows"].remove(followeeId)
