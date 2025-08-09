import os
import random

from django.contrib.auth.models import User
from django.db import models

# Create your models here.


def get_filename_ext(filename):
    basename = os.path.basename(filename)
    basename, ext = os.path.splitext(basename)
    return basename, ext

def upload_to(instance, filename):
    new_filename = random.randint(1, 10000000000)
    name, ext = get_filename_ext(filename)
    final_filename = "{new_filename}{ext}".format(new_filename=new_filename, ext=ext)
    return "books/{new_filename}/{final_filename}".format(new_filename=new_filename,final_filename=final_filename)


class Tweet(models.Model):
    # user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    image = models.ImageField(upload_to=upload_to, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

