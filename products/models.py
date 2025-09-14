from django.db import models

class Lg205Items(models.Model):
    logicalref = models.IntegerField(db_column='LOGICALREF', primary_key=True)
    code = models.CharField(db_column='CODE', unique=True, max_length=25, blank=True, null=True)
    name = models.CharField(db_column='NAME', max_length=51, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'LG_205_ITEMS'

    def __str__(self):
        return f"{self.name} ({self.code})"
