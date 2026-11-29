from collections import defaultdict
from importlib.resources import contents
import time

class NotFoundError(Exception):
    pass


class ValidationError(Exception):
    pass

class Validator:
    def __init__(self, commentService):
        self.commentService = commentService
        
    def validatePostId(self, postId):
        if not self.commentService.post_store.exists(postId):
            raise NotFoundError(f"post_id : {postId} not found in post_store")

    def validateUserId(self, userId):
        if userId is None or not isinstance(userId, str) or len(userId.strip()):
            raise ValidationError("user_id is not valid!")

    def validateCommentId(self, postId, commentId):
        self.validatePostId(postId)
        if postId not in self.commentService.postCommentMap:
            raise NotFoundError("post_id not found!")
        if commentId not in self.commentService.postCommentMap[postId]:
            raise NotFoundError('comment_id not found!')

    def validateContent(self, content):
        if content is None or len(content.strip()):
            raise ValidationError("contennt is not valid!")

class IdGenerator:
    def __init__(self):
        self.currId = 0

    def getNextId(self):
        self.currId += 1
        return self.currId

class Comment:
    def __init__(self, commentId, postId, userId, content, createdAt):
        self.commentId = commentId
        self.postId = postId
        self.userId = userId
        self.content = content
        self.createdAt = createdAt
        self.replies = []

    def addReply(self, reply):
        self.replies.append(reply)

class Reply:
    def __init__(self, replyId, content, createdAt):
        self.replyId = replyId
        self.content = content
        self.createdAt = createdAt
    

class CommentService:
    def __init__(self, post_store):
        self.post_store = post_store
        self.commentStroe = {}
        self.postCommentMap = {}
        
        self.validator = Validator(self)
        self.commentIdGenerator = IdGenerator()
        self.replyIdGenerator = IdGenerator()
        

    def add_comment(self, postId: int, userId: str, content: str) -> dict:
        """
        Create a comment and return its dictionary representation:

        {
            "id": int,
            "post_id": int,
            "user_id": str,
            "content": str,
            "created_at": float,
            "replies": []
        }

        Raises NotFoundError if post_id does not exist.
        Raises ValidationError if user_id or content is empty.
        """
        self.validator.validatePostId(postId)
        self.validator.validateUserId(userId)
        self.validator.validateContent(content)

        commentId = self.commentIdGenerator.getNextId()
        now = int(time.time())

        comment = Comment(
            commentId=commentId,
            postId=postId,
            userId=userId,
            content=content,
            createdAt=now
        )
        self.commentStroe[commentId] = comment
        if postId not in self.postCommentMap:
            self.postCommentMap[postId] = set()
        self.postCommentMap[postId].add(commentId)

        return {
            "id": comment.commentId,
            "post_id": postId,
            "user_id": userId,
            "content": content,
            "created_at": float,
            "replies": self._get_replies_list(postId=postId, comment=comment)
        }
        

    def add_reply(
        self, postId: int, commentId: int, userId: str, content: str
    ) -> dict:
        """
        Create a reply to a comment and return its dictionary representation:

        {
            "id": int,
            "post_id": int,
            "comment_id": int,
            "user_id": str,
            "content": str,
            "created_at": float
        }

        Raises NotFoundError if post_id does not exist.
        Raises NotFoundError if comment_id does not exist for the given post.
        Raises ValidationError if user_id or content is empty.
        """
        self.validator.validatePostId(postId)
        self.validator.validateCommentId(postId=postId, commentId=commentId)
        self.validator.validateUserId(userId)

        replyId = self.replyIdGenerator.getNextId()
        now = int(time.time())
        
        reply = Reply(
            replyId=replyId,
            content=content,
            createdAt=now
        )

        comment = self.commentStroe[postId][commentId]
        comment.addReply(reply)

        return {
            "id": replyId,
            "post_id": postId,
            "comment_id": commentId,
            "user_id": userId,
            "content": content,
            "created_at": now
        }

    
    def _get_replies_list(self, postId, comment):
        replies = []
        if comment is None:
            return replies

        for  reply in comment.replies:
            replyDict = {
                "id": reply.replyId,
                "post_id": postId,
                "comment_id": comment.commentID,
                "user_id": comment.userId,
                "content": reply.content,
                "created_at": reply.createdAt
            }
            replies.append(replyDict)
        
        replies.sort(key=lambda x : x['created_at'])
        return replies
        

    def get_comments(self, postId: int) -> list:
        """
        Return all comments for the given post.

        Each comment must include its "replies" list.
        Comments and replies must be returned in creation order.

        Raises NotFoundError if post_id does not exist.
        """
        self.validator.validatePostId(postId)
        comments = []
        if postId not in self.postCommentMap:
            return comments

        for commentId in self.postCommentMap[postId]:
            if commentId not in self.commentStroe:
                continue

            comment = self.commentStroe[commentId]
            commentDict = {
                "id": commentId,
                "post_id": postId,
                "user_id": comment.userId,
                "content": comment.content,
                "created_at": float(comment.createdAt),
                "replies": self._get_replies_list(postId=postId, comment=comment)
            }
            comments.append(commentDict)
        
        comments.sort(key=lambda x : x['created_at'])
        return comments
