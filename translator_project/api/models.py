from django.db import models

class Translation(models.Model):
    source_text = models.TextField()
    target_language = models.CharField(max_length=20)
    translated_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.source_text[:30]}... ➝ {self.target_language}"
