from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    bio = models.TextField(blank=True)

    profile_pic = models.ImageField(upload_to='profiles/', blank=True)

    def __str__(self):

        return self.user.username


class Post(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    content = models.TextField()

    image = models.ImageField(upload_to='posts/', blank=True)

    video = models.FileField(upload_to='videos/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return self.content


class Comment(models.Model):

    post = models.ForeignKey(Post, on_delete=models.CASCADE)

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    text = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)


class Like(models.Model):

    post = models.ForeignKey(Post, on_delete=models.CASCADE)

    user = models.ForeignKey(User, on_delete=models.CASCADE)


class Follow(models.Model):

    follower = models.ForeignKey(User, related_name="following", on_delete=models.CASCADE)

    following = models.ForeignKey(User, related_name="followers", on_delete=models.CASCADE)