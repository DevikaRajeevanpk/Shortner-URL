from django.db import models

import random, string

class ShortURL(models.Model):

    original_url = models.URLField()

    code = models.CharField(max_length=6, unique=True)

    def save(self, *args, **kwargs):

        if not self.code:

            letters_digits = string.ascii_letters + string.digits

            self.code = ''.join(random.choices(letters_digits, k=6))
            
        super().save(*args, **kwargs)
