from django.db import models

class Notes(models.Model):
    title = models.CharField(max_length=200)
    markdown_content = models.TextField()
    html_content=models.TextField()
    attachment=models.FileField(upload_to='attachments/',null=True,blank=True)