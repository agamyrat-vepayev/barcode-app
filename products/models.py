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


class Lg205Unitbarcode(models.Model):
    logicalref = models.IntegerField(db_column='LOGICALREF', primary_key=True)
    itmunitaref = models.IntegerField(db_column='ITMUNITAREF', blank=True, null=True)
    itemref = models.ForeignKey(
        Lg205Items,
        db_column='ITEMREF',
        on_delete=models.DO_NOTHING,
        blank=True,
        null=True
    )
    unitlineref = models.IntegerField(db_column='UNITLINEREF', blank=True, null=True)
    linenr = models.SmallIntegerField(db_column='LINENR', blank=True, null=True)
    barcode = models.CharField(db_column='BARCODE', max_length=25, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'LG_205_UNITBARCODE'

    def __str__(self):
        return f"{self.barcode}"
