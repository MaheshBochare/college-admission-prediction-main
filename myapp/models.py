from django.db import models

class predictor(models.Model):
        
        College_code = models.CharField(max_length=255, null=True, blank=True, db_column='College_code')
        College_Namess = models.CharField(max_length=255, null=True, blank=True, db_column='college_Namess')
        branchss  = models.CharField(max_length=512, null=True, blank=True, db_column='branchss')
        code_branch = models.CharField(max_length=255, null=True, blank=True, db_column='code_branch')
        cat_1G = models.IntegerField(null=True, blank=True, db_column='1G')
        cat_1K = models.IntegerField(null=True,blank=True,db_column='1K')
        cat_1R = models.IntegerField(null=True,blank=True,db_column='1R')
        cat_2AG = models.IntegerField(null=True, blank=True, db_column='2AG')
        cat_2AK = models.IntegerField(null=True,blank=True,db_column='2AK')
        cat_2AR =models.IntegerField(null=True,blank=True,db_column='2AR')
        cat_2BG = models.IntegerField(null=True, blank=True, db_column='2BG')
        cat_2BK = models.IntegerField(null=True,blank=True,db_column='2BK')
        cat_2BR =models.IntegerField(null=True,blank=True,db_column='2BR')
        cat_3AG = models.IntegerField(null=True, blank=True, db_column='3AG')
        cat_3AK = models.IntegerField(null=True,blank=True,db_column='3AK')
        cat_3AR =models.IntegerField(null=True,blank=True,db_column='3AR')
        cat_3BG = models.IntegerField(null=True, blank=True, db_column='3BG')
        cat_3BK = models.IntegerField(null=True,blank=True,db_column='3BK')
        cat_3BR =models.IntegerField(null=True,blank=True,db_column='3BR')
        cat_GM = models.IntegerField(null=True, blank=True, db_column='GM')
        cat_GMK = models.IntegerField(null=True,blank=True,db_column='GMK')
        cat_GMR =models.IntegerField(null=True,blank=True,db_column='GMR')
        cat_SCG = models.IntegerField(null=True, blank=True, db_column='SCG')
        cat_SCK = models.IntegerField(null=True,blank=True,db_column='SCK')
        cat_SCR =models.IntegerField(null=True,blank=True,db_column='SCR')
        cat_STG = models.IntegerField(null=True, blank=True, db_column='STG')
        cat_STK = models.IntegerField(null=True,blank=True,db_column='STK')
        cat_STR =models.IntegerField(null=True,blank=True,db_column='STR')
      
       
      
        
        class Meta:
            verbose_name = "predictor"
            verbose_name_plural = "predictors"

        def __str__(self):
             excluded_fields = ['id']  # Example: Exclude 'id'
             field_values = [
                 f"{field.name}: {getattr(self, field.name)}"
                 for field in self._meta.fields if field.name not in excluded_fields
             ]
             return ", ".join(field_values)
# Django Model for File Upload
class DatasetUpload(models.Model):
    file = models.FileField(upload_to='datasets/')
    round_type = models.CharField(max_length=50)
    year = models.CharField(max_length=2)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.file.name} ({self.round_type} - {self.year})"


# Quick Links
class QuickLink(models.Model):
    title = models.CharField(max_length=100)
    url = models.URLField()

    def __str__(self):
        return self.title

# Interactive Statistics
class Statistic(models.Model):
    name = models.CharField(max_length=100)
    value = models.CharField(max_length=50)

    def __str__(self):
        return self.name

# Featured College
class FeaturedCollege(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name
    
class CollegeCutoff(models.Model):
    collegename = models.CharField(max_length=255)
    college_code = models.CharField(max_length=20)
    brabchcc = models.CharField(max_length=100)
    code_branch = models.CharField(max_length=100)
    stream = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    college_type = models.CharField(max_length=100)
    branch = models.CharField(max_length=100)
    category_round_year = models.CharField(max_length=100)
    cutoff = models.CharField(max_length=100, null=True, blank=True)
    category = models.CharField(max_length=50)
    round = models.IntegerField()
    year = models.IntegerField()

    def __str__(self):
    
        return f"{self.collegename} - {self.branch} ({self.category}, {self.year})"
# Create your models here.

class cutoffrank(models.Model):
        College_code = models.CharField(max_length=255, null=True, blank=True, db_column='College_code')
        college_Namess = models.CharField(max_length=255, null=True, blank=True, db_column='college_Namess')
        branchss = models.CharField(max_length=255, null=True, blank=True, db_column='branchss')
        code_branch = models.CharField(max_length=255, null=True, blank=True, db_column='code_branch')
        Location = models.CharField(max_length=255, null=True, blank=True, db_column='Location')
        CollegeType  =  models.CharField(max_length=255, null=True, blank=True, db_column='CollegeType')
        BRANCH =  models.CharField(max_length=255, null=True, blank=True, db_column='BRANCH')
    
          # 1G_mockgen24 to 1G_2extgen24
        R_1G_mock24 = models.IntegerField(null=True, blank=True, db_column='1G_mock24')
        R_1K_mock24 = models.IntegerField(null=True, blank=True, db_column='1K_mock24')
        R_1R_mock24 = models.IntegerField(null=True, blank=True, db_column='1R_mock24')
        R_2AG_mock24 = models.IntegerField(null=True, blank=True, db_column='2AG_mock24')
        R_2AK_mock24 = models.IntegerField(null=True, blank=True, db_column='2AK_mock24')
        R_2AR_mock24 = models.IntegerField(null=True, blank=True, db_column='2AR_mock24')
        R_2BG_mock24 = models.IntegerField(null=True, blank=True, db_column='2BG_mock24')
        R_2BK_mock24= models.IntegerField(null=True, blank=True, db_column='2BK_mock24')
        R_2BR_mock24 = models.IntegerField(null=True, blank=True, db_column='2BR_mock24')
        R_3AG_mock24 = models.IntegerField(null=True, blank=True, db_column='3AG_mock24')
        R_3AK_mock24 = models.IntegerField(null=True, blank=True, db_column='3AK_mock24')
        R_3AR_mock24 = models.IntegerField(null=True, blank=True, db_column='3AR_mock24')
        R_3BG_mock24 = models.IntegerField(null=True, blank=True, db_column='3BG_mock24')
        R_3BK_mock24 = models.IntegerField(null=True, blank=True, db_column='3BK_mock24')
        R_3BR_mock24 = models.IntegerField(null=True, blank=True, db_column='3BR_mcok24')
        R_GM_mock24= models.IntegerField(null=True, blank=True, db_column='GM_mock24')
        R_GMK_mock24 = models.IntegerField(null=True, blank=True, db_column='GMK_mock24')
        R_GMR_mock24 = models.IntegerField(null=True, blank=True, db_column='GMR_mock24')
        R_SCG_mock24 = models.IntegerField(null=True, blank=True, db_column='SCG_mock24')
        R_SCK_mock24 = models.IntegerField(null=True, blank=True, db_column='SCK_mock24')
        R_SCR_mock24 = models.IntegerField(null=True, blank=True, db_column='SCR_mock24')
        R_STG_mock24 = models.IntegerField(null=True, blank=True, db_column='STG_mock24')
        R_STK_mock24 = models.IntegerField(null=True, blank=True, db_column='STK_mock24')

            # 1G_1gen24 to 1G_2extgen24
        R_1G_1gen24 = models.IntegerField(null=True, blank=True, db_column='1G_1gen24')
        R_1K_1gen24 = models.IntegerField(null=True, blank=True, db_column='1K_1gen24')
        R_1R_1gen24 = models.IntegerField(null=True, blank=True, db_column='1R_1gen24')
        R_2AG_1gen24 = models.IntegerField(null=True, blank=True, db_column='2AG_1gen24')
        R_2AK_1gen24 = models.IntegerField(null=True, blank=True, db_column='2AK_1gen24')
        R_2AR_1gen24 = models.IntegerField(null=True, blank=True, db_column='2AR_1gen24')
        R_2BG_1gen24 = models.IntegerField(null=True, blank=True, db_column='2BG_1gen24')
        R_2BK_1gen24 = models.IntegerField(null=True, blank=True, db_column='2BK_1gen24')
        R_2BR_1gen24 = models.IntegerField(null=True, blank=True, db_column='2BR_1gen24')
        R_3AG_1gen24 = models.IntegerField(null=True, blank=True, db_column='3AG_1gen24')
        R_3AK_1gen24 = models.IntegerField(null=True, blank=True, db_column='3AK_1gen24')
        R_3AR_1gen24 = models.IntegerField(null=True, blank=True, db_column='3AR_1gen24')
        R_3BG_1gen24 = models.IntegerField(null=True, blank=True, db_column='3BG_1gen24')
        R_3BK_1gen24 = models.IntegerField(null=True, blank=True, db_column='3BK_1gen24')
        R_3BR_1gen24 = models.IntegerField(null=True, blank=True, db_column='3BR_1gen24')
        R_GM_1gen24 = models.IntegerField(null=True, blank=True, db_column='GM_1gen24')
        R_GMK_1gen24 = models.IntegerField(null=True, blank=True, db_column='GMK_1gen24')
        R_GMR_1gen24 = models.IntegerField(null=True, blank=True, db_column='GMR_1gen24')
        R_SCG_1gen24 = models.IntegerField(null=True, blank=True, db_column='SCG_1gen24')
        R_SCK_1gen24 = models.IntegerField(null=True, blank=True, db_column='SCK_1gen24')
        R_SCR_1gen24 = models.IntegerField(null=True, blank=True, db_column='SCR_1gen24')
        R_STG_1gen24 = models.IntegerField(null=True, blank=True, db_column='STG_1gen24')
        R_STK_1gen24 = models.IntegerField(null=True, blank=True, db_column='STK_1gen24')
        R_STR_1gen24 = models.IntegerField(null=True, blank=True, db_column='STR_1gen24')

        # 1G_2gen24 to 1G_2extgen24
        R_1G_2gen24 = models.IntegerField(null=True, blank=True, db_column='1G_2gen24')
        R_1K_2gen24 = models.IntegerField(null=True, blank=True, db_column='1K_2gen24')
        R_1R_2gen24 = models.IntegerField(null=True, blank=True, db_column='1R_2gen24')
        R_2AG_2gen24 = models.IntegerField(null=True, blank=True, db_column='2AG_2gen24')
        R_2AK_2gen24 = models.IntegerField(null=True, blank=True, db_column='2AK_2gen24')
        R_2AR_2gen24 = models.IntegerField(null=True, blank=True, db_column='2AR_2gen24')
        R_2BG_2gen24 = models.IntegerField(null=True, blank=True, db_column='2BG_2gen24')
        R_2BK_2gen24 = models.IntegerField(null=True, blank=True, db_column='2BK_2gen24')
        R_2BR_2gen24 = models.IntegerField(null=True, blank=True, db_column='2BR_2gen24')
        R_3AG_2gen24 = models.IntegerField(null=True, blank=True, db_column='3AG_2gen24')
        R_3AK_2gen24 = models.IntegerField(null=True, blank=True, db_column='3AK_2gen24')
        R_3AR_2gen24 = models.IntegerField(null=True, blank=True, db_column='3AR_2gen24')
        R_3BG_2gen24 = models.IntegerField(null=True, blank=True, db_column='3BG_2gen24')
        R_3BK_2gen24 = models.IntegerField(null=True, blank=True, db_column='3BK_2gen24')
        R_3BR_2gen24 = models.IntegerField(null=True, blank=True, db_column='3BR_2gen24')
        R_GM_2gen24 = models.IntegerField(null=True, blank=True, db_column='GM_2gen24')
        R_GMK_2gen24 = models.IntegerField(null=True, blank=True, db_column='GMK_2gen24')
        R_GMR_2gen24 = models.IntegerField(null=True, blank=True, db_column='GMR_2gen24')
        R_SCG_2gen24 = models.IntegerField(null=True, blank=True, db_column='SCG_2gen24')
        R_SCK_2gen24 = models.IntegerField(null=True, blank=True, db_column='SCK_2gen24')
        R_SCR_2gen24 = models.IntegerField(null=True, blank=True, db_column='SCR_2gen24')
        R_STG_2gen24 = models.IntegerField(null=True, blank=True, db_column='STG_2gen24')
        R_STK_2gen24 = models.IntegerField(null=True, blank=True, db_column='STK_2gen24')
        R_STR_2gen24 = models.IntegerField(null=True, blank=True, db_column='STR_2gen24')


        # 1G_2gen24 to 1G_2extgen24
        R_1G_2extgen24 = models.IntegerField(null=True, blank=True, db_column='1G_2extgen24')
        R_1K_2extgen24 = models.IntegerField(null=True, blank=True, db_column='1K_2extgen24')
        R_1R_2extgen24 = models.IntegerField(null=True, blank=True, db_column='1R_2extgen24')
        R_2AG_2extgen24 = models.IntegerField(null=True, blank=True, db_column='2AG_2extgen24')
        R_2AK_2extgen24 = models.IntegerField(null=True, blank=True, db_column='2AK_2extgen24')
        R_2AR_2extgen24 = models.IntegerField(null=True, blank=True, db_column='2AR_2extgen24')
        R_2BG_2extgen24 = models.IntegerField(null=True, blank=True, db_column='2BG_2extgen24')
        R_2BK_2extgen24 = models.IntegerField(null=True, blank=True, db_column='2BK_2extgen24')
        R_2BR_2extgen24 = models.IntegerField(null=True, blank=True, db_column='2BR_2extgen24')
        R_3AG_2extgen24 = models.IntegerField(null=True, blank=True, db_column='3AG_2extgen24')
        R_3AK_2extgen24 = models.IntegerField(null=True, blank=True, db_column='3AK_2extgen24')
        R_3AR_2extgen24 = models.IntegerField(null=True, blank=True, db_column='3AR_2extgen24')
        R_3BG_2extgen24 = models.IntegerField(null=True, blank=True, db_column='3BG_2extgen24')
        R_3BK_2extgen24 = models.IntegerField(null=True, blank=True, db_column='3BK_2extgen24')
        R_3BR_2extgen24 = models.IntegerField(null=True, blank=True, db_column='3BR_2extgen24')
        R_GM_2extgen24 = models.IntegerField(null=True, blank=True, db_column='GM_2extgen24')
        R_GMK_2extgen24 = models.IntegerField(null=True, blank=True, db_column='GMK_2extgen24')
        R_GMR_2extgen24 = models.IntegerField(null=True, blank=True, db_column='GMR_2extgen24')
        R_SCG_2extgen24 = models.IntegerField(null=True, blank=True, db_column='SCG_2extgen24')
        R_SCK_2extgen24 = models.IntegerField(null=True, blank=True, db_column='SCK_2extgen24')
        R_SCR_2extgen24 = models.IntegerField(null=True, blank=True, db_column='SCR_2extgen24')
        R_STG_2extgen24 = models.IntegerField(null=True, blank=True, db_column='STG_2extgen24')
        R_STK_2extgen24 = models.IntegerField(null=True, blank=True, db_column='STK_2extgen24')
        R_STR_2extgen24 = models.IntegerField(null=True, blank=True, db_column='STR_2extgen24')

                # 1G_1gen23 to 1G_2extgen23
        R_1G_1gen23 = models.IntegerField(null=True, blank=True, db_column='1G_1gen23')
        R_1K_1gen23 = models.IntegerField(null=True, blank=True, db_column='1K_1gen23')
        R_1R_1gen23 = models.IntegerField(null=True, blank=True, db_column='1R_1gen23')
        R_2AG_1gen23 = models.IntegerField(null=True, blank=True, db_column='2AG_1gen23')
        R_2AK_1gen23 = models.IntegerField(null=True, blank=True, db_column='2AK_1gen23')
        R_2AR_1gen23 = models.IntegerField(null=True, blank=True, db_column='2AR_1gen23')
        R_2BG_1gen23 = models.IntegerField(null=True, blank=True, db_column='2BG_1gen23')
        R_2BK_1gen23 = models.IntegerField(null=True, blank=True, db_column='2BK_1gen23')
        R_2BR_1gen23 = models.IntegerField(null=True, blank=True, db_column='2BR_1gen23')
        R_3AG_1gen23 = models.IntegerField(null=True, blank=True, db_column='3AG_1gen23')
        R_3AK_1gen23 = models.IntegerField(null=True, blank=True, db_column='3AK_1gen23')
        R_3AR_1gen23 = models.IntegerField(null=True, blank=True, db_column='3AR_1gen23')
        R_3BG_1gen24 = models.IntegerField(null=True, blank=True, db_column='3BG_1gen23')
        R_3BK_1gen23 = models.IntegerField(null=True, blank=True, db_column='3BK_1gen23')
        R_3BR_1gen23 = models.IntegerField(null=True, blank=True, db_column='3BR_1gen23')
        R_GM_1gen23= models.IntegerField(null=True, blank=True, db_column='GM_1gen23')
        R_GMK_1gen23 = models.IntegerField(null=True, blank=True, db_column='GMK_1gen23')
        R_GMR_1gen23 = models.IntegerField(null=True, blank=True, db_column='GMR_1gen23')
        R_SCG_1gen23 = models.IntegerField(null=True, blank=True, db_column='SCG_1gen23')
        R_SCK_1gen23 = models.IntegerField(null=True, blank=True, db_column='SCK_1gen23')
        R_SCR_1gen23 = models.IntegerField(null=True, blank=True, db_column='SCR_1gen23')
        R_STG_1gen23 = models.IntegerField(null=True, blank=True, db_column='STG_1gen23')
        R_STK_1gen23 = models.IntegerField(null=True, blank=True, db_column='STK_1gen23')
        R_STR_1gen23 = models.IntegerField(null=True, blank=True, db_column='STR_1gen23')

        # 1G_2gen24 to 1G_2extgen24
        R_1G_2gen23 = models.IntegerField(null=True, blank=True, db_column='1G_2gen23')
        R_1K_2gen23 = models.IntegerField(null=True, blank=True, db_column='1K_2gen23')
        R_1R_2gen23 = models.IntegerField(null=True, blank=True, db_column='1R_2gen23')
        R_2AG_2gen23 = models.IntegerField(null=True, blank=True, db_column='2AG_2gen23')
        R_2AK_2gen23 = models.IntegerField(null=True, blank=True, db_column='2AK_2gen23')
        R_2AR_2gen23 = models.IntegerField(null=True, blank=True, db_column='2AR_2gen23')
        R_2BG_2gen23 = models.IntegerField(null=True, blank=True, db_column='2BG_2gen23')
        R_2BK_2gen23 = models.IntegerField(null=True, blank=True, db_column='2BK_2gen23')
        R_2BR_2gen23 = models.IntegerField(null=True, blank=True, db_column='2BR_2gen23')
        R_3AG_2gen23 = models.IntegerField(null=True, blank=True, db_column='3AG_2gen23')
        R_3AK_2gen23 = models.IntegerField(null=True, blank=True, db_column='3AK_2gen23')
        R_3AR_2gen23 = models.IntegerField(null=True, blank=True, db_column='3AR_2gen23')
        R_3BG_2gen23 = models.IntegerField(null=True, blank=True, db_column='3BG_2gen23')
        R_3BK_2gen23 = models.IntegerField(null=True, blank=True, db_column='3BK_2gen23')
        R_3BR_2gen23 = models.IntegerField(null=True, blank=True, db_column='3BR_2gen23')
        R_GM_2gen23 = models.IntegerField(null=True, blank=True, db_column='GM_2gen23')
        R_GMK_2gen23 = models.IntegerField(null=True, blank=True, db_column='GMK_2gen23')
        R_GMR_2gen23 = models.IntegerField(null=True, blank=True, db_column='GMR_2gen23')
        R_SCG_2gen23 = models.IntegerField(null=True, blank=True, db_column='SCG_2gen23')
        R_SCK_2gen23 = models.IntegerField(null=True, blank=True, db_column='SCK_2gen23')
        R_SCR_2gen23 = models.IntegerField(null=True, blank=True, db_column='SCR_2gen23')
        R_STG_2gen23 = models.IntegerField(null=True, blank=True, db_column='STG_2gen23')
        R_STK_2gen23 = models.IntegerField(null=True, blank=True, db_column='STK_2gen23')
        R_STR_2gen23 = models.IntegerField(null=True, blank=True, db_column='STR_2gen23')

        # 1G_2gen24 to 1G_2extgen24
        R_1G_2extgen23 = models.IntegerField(null=True, blank=True, db_column='1G_2extgen23')
        R_1K_2extgen23 = models.IntegerField(null=True, blank=True, db_column='1K_2extgen23')
        R_1R_2extgen23 = models.IntegerField(null=True, blank=True, db_column='1R_2extgen23')
        R_2AG_2extgen23 = models.IntegerField(null=True, blank=True, db_column='2AG_2extgen23')
        R_2AK_2extgen23 = models.IntegerField(null=True, blank=True, db_column='2AK_2extgen23')
        R_2AR_2extgen23 = models.IntegerField(null=True, blank=True, db_column='2AR_2extgen23')
        R_2BG_2extgen23 = models.IntegerField(null=True, blank=True, db_column='2BG_2extgen23')
        R_2BK_2extgen23= models.IntegerField(null=True, blank=True, db_column='2BK_2extgen23')
        R_2BR_2extgen23 = models.IntegerField(null=True, blank=True, db_column='2BR_2extgen23')
        R_3AG_2extgen23 = models.IntegerField(null=True, blank=True, db_column='3AG_2extgen23')
        R_3AK_2extgen23 = models.IntegerField(null=True, blank=True, db_column='3AK_2extgen23')
        R_3AR_2extgen23 = models.IntegerField(null=True, blank=True, db_column='3AR_2extgen23')
        R_3BG_2extgen23 = models.IntegerField(null=True, blank=True, db_column='3BG_2extgen23')
        R_3BK_2extgen23 = models.IntegerField(null=True, blank=True, db_column='3BK_2extgen23')
        R_3BR_2extgen23 = models.IntegerField(null=True, blank=True, db_column='3BR_2extgen23')
        R_GM_2extgen23= models.IntegerField(null=True, blank=True, db_column='GM_2extgen23')
        R_GMK_2extgen23 = models.IntegerField(null=True, blank=True, db_column='GMK_2extgen23')
        R_GMR_2extgen23 = models.IntegerField(null=True, blank=True, db_column='GMR_2extgen23')
        R_SCG_2extgen23 = models.IntegerField(null=True, blank=True, db_column='SCG_2extgen23')
        R_SCK_2extgen23 = models.IntegerField(null=True, blank=True, db_column='SCK_2extgen23')
        R_SCR_2extgen23 = models.IntegerField(null=True, blank=True, db_column='SCR_2extgen23')
        R_STG_2extgen23 = models.IntegerField(null=True, blank=True, db_column='STG_2extgen23')
        R_STK_2extgen23 = models.IntegerField(null=True, blank=True, db_column='STK_2extgen23')
        R_STR_2extgen23 = models.IntegerField(null=True, blank=True, db_column='STR_2extgen23')

                # 1G_1gen22 to 1G_2extgen22
        R_1G_1gen22 = models.IntegerField(null=True, blank=True, db_column='1G_1gen22')
        R_1K_1gen22 = models.IntegerField(null=True, blank=True, db_column='1K_1gen22')
        R_1R_1gen22 = models.IntegerField(null=True, blank=True, db_column='1R_1gen22')
        R_2AG_1gen22 = models.IntegerField(null=True, blank=True, db_column='2AG_1gen22')
        R_2AK_1gen22 = models.IntegerField(null=True, blank=True, db_column='2AK_1gen22')
        R_2AR_1gen22 = models.IntegerField(null=True, blank=True, db_column='2AR_1gen22')
        R_2BG_1gen22 = models.IntegerField(null=True, blank=True, db_column='2BG_1gen22')
        R_2BK_1gen22 = models.IntegerField(null=True, blank=True, db_column='2BK_1gen22')
        R_2BR_1gen22 = models.IntegerField(null=True, blank=True, db_column='2BR_1gen22')
        R_3AG_1gen22 = models.IntegerField(null=True, blank=True, db_column='3AG_1gen22')
        R_3AK_1gen22 = models.IntegerField(null=True, blank=True, db_column='3AK_1gen22')
        R_3AR_1gen22 = models.IntegerField(null=True, blank=True, db_column='3AR_1gen22')
        R_3BG_1gen22 = models.IntegerField(null=True, blank=True, db_column='3BG_1gen22')
        R_3BK_1gen22 = models.IntegerField(null=True, blank=True, db_column='3BK_1gen22')
        R_3BR_1gen22 = models.IntegerField(null=True, blank=True, db_column='3BR_1gen22')
        R_GM_1gen22= models.IntegerField(null=True, blank=True, db_column='GM_1gen22')
        R_GMK_1gen22 = models.IntegerField(null=True, blank=True, db_column='GMK_1gen22')
        R_GMR_1gen22 = models.IntegerField(null=True, blank=True, db_column='GMR_1gen22')
        R_SCG_1gen22= models.IntegerField(null=True, blank=True, db_column='SCG_1gen22')
        R_SCK_1gen22= models.IntegerField(null=True, blank=True, db_column='SCK_1gen22')
        R_SCR_1gen22 = models.IntegerField(null=True, blank=True, db_column='SCR_1gen22')
        R_STG_1gen22 = models.IntegerField(null=True, blank=True, db_column='STG_1gen22')
        R_STK_1gen22 = models.IntegerField(null=True, blank=True, db_column='STK_1gen22')
        R_STR_1gen22 = models.IntegerField(null=True, blank=True, db_column='STR_1gen22')

        # 1G_2gen22 to 1G_2extgen22
        R_1G_2gen22 = models.IntegerField(null=True, blank=True, db_column='1G_2gen22')
        R_1K_2gen22 = models.IntegerField(null=True, blank=True, db_column='1K_2gen22')
        R_1R_2gen22 = models.IntegerField(null=True, blank=True, db_column='1R_2gen22')
        R_2AG_2gen22 = models.IntegerField(null=True, blank=True, db_column='2AG_2gen22')
        R_2AK_2gen22 = models.IntegerField(null=True, blank=True, db_column='2AK_2gen22')
        R_2AR_2gen22 = models.IntegerField(null=True, blank=True, db_column='2AR_2gen22')
        R_2BG_2gen22 = models.IntegerField(null=True, blank=True, db_column='2BG_2gen22')
        R_2BK_2gen22 = models.IntegerField(null=True, blank=True, db_column='2BK_2gen22')
        R_2BR_2gen22 = models.IntegerField(null=True, blank=True, db_column='2BR_2gen22')
        R_3AG_2gen22 = models.IntegerField(null=True, blank=True, db_column='3AG_2gen22')
        R_3AK_2gen22 = models.IntegerField(null=True, blank=True, db_column='3AK_2gen22')
        R_3AR_2gen22 = models.IntegerField(null=True, blank=True, db_column='3AR_2gen22')
        R_3BG_2gen22 = models.IntegerField(null=True, blank=True, db_column='3BG_2gen22')
        R_3BK_2gen22 = models.IntegerField(null=True, blank=True, db_column='3BK_2gen22')
        R_3BR_2gen22 = models.IntegerField(null=True, blank=True, db_column='3BR_2gen22')
        R_GM_2gen22= models.IntegerField(null=True, blank=True, db_column='GM_2gen22')
        R_GMK_2gen22 = models.IntegerField(null=True, blank=True, db_column='GMK_2gen22')
        R_GMR_2gen22 = models.IntegerField(null=True, blank=True, db_column='GMR_2gen22')
        R_SCG_2gen22 = models.IntegerField(null=True, blank=True, db_column='SCG_2gen22')
        R_SCK_2gen22 = models.IntegerField(null=True, blank=True, db_column='SCK_2gen22')
        R_SCR_2gen22 = models.IntegerField(null=True, blank=True, db_column='SCR_2gen22')
        R_STG_2gen22 = models.IntegerField(null=True, blank=True, db_column='STG_2gen22')
        R_STK_2gen22 = models.IntegerField(null=True, blank=True, db_column='STK_2gen22')
        R_STR_2gen22 = models.IntegerField(null=True, blank=True, db_column='STR_2gen22')

        # 1G_2gen22 to 1G_2extgen22
        R_1G_2extgen22 = models.IntegerField(null=True, blank=True, db_column='1G_2extgen22')
        R_1K_2extgen22 = models.IntegerField(null=True, blank=True, db_column='1K_2extgen22')
        R_1R_2extgen22 = models.IntegerField(null=True, blank=True, db_column='1R_2extgen22')
        R_2AG_2extgen22 = models.IntegerField(null=True, blank=True, db_column='2AG_2extgen22')
        R_2AK_2extgen22 = models.IntegerField(null=True, blank=True, db_column='2AK_2extgen22')
        R_2AR_2extgen22 = models.IntegerField(null=True, blank=True, db_column='2AR_2extgen22')
        R_2BG_2extgen22 = models.IntegerField(null=True, blank=True, db_column='2BG_2extgen22')
        R_2BK_2extgen22= models.IntegerField(null=True, blank=True, db_column='2BK_2extgen22')
        R_2BR_2extgen22 = models.IntegerField(null=True, blank=True, db_column='2BR_2extgen22')
        R_3AG_2extgen22 = models.IntegerField(null=True, blank=True, db_column='3AG_2extgen22')
        R_3AK_2extgen22 = models.IntegerField(null=True, blank=True, db_column='3AK_2extgen22')
        R_3AR_2extgen22 = models.IntegerField(null=True, blank=True, db_column='3AR_2extgen22')
        R_3BG_2extgen22 = models.IntegerField(null=True, blank=True, db_column='3BG_2extgen22')
        R_3BK_2extgen22 = models.IntegerField(null=True, blank=True, db_column='3BK_2extgen22')
        R_3BR_2extgen22 = models.IntegerField(null=True, blank=True, db_column='3BR_2extgen22')
        R_GM_2extgen22= models.IntegerField(null=True, blank=True, db_column='GM_2extgen22')
        R_GMK_2extgen22 = models.IntegerField(null=True, blank=True, db_column='GMK_2extgen22')
        R_GMR_2extgen22 = models.IntegerField(null=True, blank=True, db_column='GMR_2extgen22')
        R_SCG_2extgen22 = models.IntegerField(null=True, blank=True, db_column='SCG_2extgen22')
        R_SCK_2extgen22 = models.IntegerField(null=True, blank=True, db_column='SCK_2extgen22')
        R_SCR_2extgen22 = models.IntegerField(null=True, blank=True, db_column='SCR_2extgen22')
        R_STG_2extgen22 = models.IntegerField(null=True, blank=True, db_column='STG_2extgen22')
        R_STK_2extgen22 = models.IntegerField(null=True, blank=True, db_column='STK_2extgen22')
        R_STR_2extgen22 = models.IntegerField(null=True, blank=True, db_column='STR_2extgen22')

        
                # 1G_1gen21 to 1G_2extgen21
        R_1G_1gen21 = models.IntegerField(null=True, blank=True, db_column='1G_1gen21')
        R_1K_1gen21 = models.IntegerField(null=True, blank=True, db_column='1K_1gen21')
        R_1R_1gen21 = models.IntegerField(null=True, blank=True, db_column='1R_1gen21')
        R_2AG_1gen21 = models.IntegerField(null=True, blank=True, db_column='2AG_1gen21')
        R_2AK_1gen21 = models.IntegerField(null=True, blank=True, db_column='2AK_1gen21')
        R_2AR_1gen21 = models.IntegerField(null=True, blank=True, db_column='2AR_1gen21')
        R_2BG_1gen21 = models.IntegerField(null=True, blank=True, db_column='2BG_1gen21')
        R_2BK_1gen21 = models.IntegerField(null=True, blank=True, db_column='2BK_1gen21')
        R_2BR_1gen21 = models.IntegerField(null=True, blank=True, db_column='2BR_1gen21')
        R_3AG_1gen21 = models.IntegerField(null=True, blank=True, db_column='3AG_1gen21')
        R_3AK_1gen21 = models.IntegerField(null=True, blank=True, db_column='3AK_1gen21')
        R_3AR_1gen21 = models.IntegerField(null=True, blank=True, db_column='3AR_1gen21')
        R_3BG_1gen21 = models.IntegerField(null=True, blank=True, db_column='3BG_1gen21')
        R_3BK_1gen21 = models.IntegerField(null=True, blank=True, db_column='3BK_1gen21')
        R_3BR_1gen21 = models.IntegerField(null=True, blank=True, db_column='3BR_1gen21')
        R_GM_1gen21= models.IntegerField(null=True, blank=True, db_column='GM_1gen21')
        R_GMK_1gen21 = models.IntegerField(null=True, blank=True, db_column='GMK_1gen21')
        R_GMR_1gen21 = models.IntegerField(null=True, blank=True, db_column='GMR_1gen21')
        R_SCG_1gen21= models.IntegerField(null=True, blank=True, db_column='SCG_1gen21')
        R_SCK_1gen21= models.IntegerField(null=True, blank=True, db_column='SCK_1gen21')
        R_SCR_1gen21 = models.IntegerField(null=True, blank=True, db_column='SCR_1gen21')
        R_STG_1gen21 = models.IntegerField(null=True, blank=True, db_column='STG_1gen21')
        R_STK_1gen21 = models.IntegerField(null=True, blank=True, db_column='STK_1gen21')
        R_STR_1gen21 = models.IntegerField(null=True, blank=True, db_column='STR_1gen21')

        # 1G_2gen21 to 1G_2extgen21
        R_1G_2gen21 = models.IntegerField(null=True, blank=True, db_column='1G_2gen21')
        R_1K_2gen21 = models.IntegerField(null=True, blank=True, db_column='1K_2gen21')
        R_1R_2gen21 = models.IntegerField(null=True, blank=True, db_column='1R_2gen21')
        R_2AG_2gen21 = models.IntegerField(null=True, blank=True, db_column='2AG_2gen21')
        R_2AK_2gen21 = models.IntegerField(null=True, blank=True, db_column='2AK_2gen21')
        R_2AR_2gen21 = models.IntegerField(null=True, blank=True, db_column='2AR_2gen21')
        R_2BG_2gen21 = models.IntegerField(null=True, blank=True, db_column='2BG_2gen21')
        R_2BK_2gen21 = models.IntegerField(null=True, blank=True, db_column='2BK_2gen21')
        R_2BR_2gen21 = models.IntegerField(null=True, blank=True, db_column='2BR_2gen21')
        R_3AG_2gen21 = models.IntegerField(null=True, blank=True, db_column='3AG_2gen21')
        R_3AK_2gen21 = models.IntegerField(null=True, blank=True, db_column='3AK_2gen21')
        R_3AR_2gen21 = models.IntegerField(null=True, blank=True, db_column='3AR_2gen21')
        R_3BG_2gen21 = models.IntegerField(null=True, blank=True, db_column='3BG_2gen21')
        R_3BK_2gen21 = models.IntegerField(null=True, blank=True, db_column='3BK_2gen21')
        R_3BR_2gen21 = models.IntegerField(null=True, blank=True, db_column='3BR_2gen21')
        R_GM_2gen21= models.IntegerField(null=True, blank=True, db_column='GM_2gen21')
        R_GMK_2gen21 = models.IntegerField(null=True, blank=True, db_column='GMK_2gen21')
        R_GMR_2gen21 = models.IntegerField(null=True, blank=True, db_column='GMR_2gen21')
        R_SCG_2gen21 = models.IntegerField(null=True, blank=True, db_column='SCG_2gen21')
        R_SCK_2gen21 = models.IntegerField(null=True, blank=True, db_column='SCK_2gen21')
        R_SCR_2gen21 = models.IntegerField(null=True, blank=True, db_column='SCR_2gen21')
        R_STG_2gen21 = models.IntegerField(null=True, blank=True, db_column='STG_2gen21')
        R_STK_2gen21 = models.IntegerField(null=True, blank=True, db_column='STK_2gen21')
        R_STR_2gen21 = models.IntegerField(null=True, blank=True, db_column='STR_2gen21')

        # 1G_2gen21 to 1G_2extgen21
        R_1G_2extgen21 = models.IntegerField(null=True, blank=True, db_column='1G_2extgen21')
        R_1K_2extgen21 = models.IntegerField(null=True, blank=True, db_column='1K_2extgen21')
        R_1R_2extgen21 = models.IntegerField(null=True, blank=True, db_column='1R_2extgen21')
        R_2AG_2extgen21 = models.IntegerField(null=True, blank=True, db_column='2AG_2extgen21')
        R_2AK_2extgen21 = models.IntegerField(null=True, blank=True, db_column='2AK_2extgen21')
        R_2AR_2extgen21 = models.IntegerField(null=True, blank=True, db_column='2AR_2extgen21')
        R_2BG_2extgen21 = models.IntegerField(null=True, blank=True, db_column='2BG_2extgen21')
        R_2BK_2extgen21= models.IntegerField(null=True, blank=True, db_column='2BK_2extgen21')
        R_2BR_2extgen21 = models.IntegerField(null=True, blank=True, db_column='2BR_2extgen21')
        R_3AG_2extgen21 = models.IntegerField(null=True, blank=True, db_column='3AG_2extgen21')
        R_3AK_2extgen21 = models.IntegerField(null=True, blank=True, db_column='3AK_2extgen21')
        R_3AR_2extgen21 = models.IntegerField(null=True, blank=True, db_column='3AR_2extgen21')
        R_3BG_2extgen21 = models.IntegerField(null=True, blank=True, db_column='3BG_2extgen21')
        R_3BK_2extgen21 = models.IntegerField(null=True, blank=True, db_column='3BK_2extgen21')
        R_3BR_2extgen21 = models.IntegerField(null=True, blank=True, db_column='3BR_2extgen21')
        R_GM_2extgen21= models.IntegerField(null=True, blank=True, db_column='GM_2extgen21')
        R_GMK_2extgen21 = models.IntegerField(null=True, blank=True, db_column='GMK_2extgen21')
        R_GMR_2extgen21 = models.IntegerField(null=True, blank=True, db_column='GMR_2extgen21')
        R_SCG_2extgen21 = models.IntegerField(null=True, blank=True, db_column='SCG_2extgen21')
        R_SCK_2extgen21 = models.IntegerField(null=True, blank=True, db_column='SCK_2extgen21')
        R_SCR_2extgen21 = models.IntegerField(null=True, blank=True, db_column='SCR_2extgen21')
        R_STG_2extgen21 = models.IntegerField(null=True, blank=True, db_column='STG_2extgen21')
        R_STK_2extgen21 = models.IntegerField(null=True, blank=True, db_column='STK_2extgen21')




        # 1G_mockgen20 to 1G_2extgen20
        R_1G_mock20 = models.IntegerField(null=True, blank=True, db_column='1G_mock20')
        R_1K_mock20 = models.IntegerField(null=True, blank=True, db_column='1K_mock20')
        R_1R_mock20 = models.IntegerField(null=True, blank=True, db_column='1R_mock20')
        R_2AG_mock20 = models.IntegerField(null=True, blank=True, db_column='2AG_mock20')
        R_2AK_mock20 = models.IntegerField(null=True, blank=True, db_column='2AK_mock20')
        R_2AR_mock20 = models.IntegerField(null=True, blank=True, db_column='2AR_mock20')
        R_2BG_mock20 = models.IntegerField(null=True, blank=True, db_column='2BG_mock20')
        R_2BK_mock20= models.IntegerField(null=True, blank=True, db_column='2BK_mock20')
        R_2BR_mock20 = models.IntegerField(null=True, blank=True, db_column='2BR_mock20')
        R_3AG_mock20 = models.IntegerField(null=True, blank=True, db_column='3AG_mock20')
        R_3AK_mock20 = models.IntegerField(null=True, blank=True, db_column='3AK_mock20')
        R_3AR_mock20 = models.IntegerField(null=True, blank=True, db_column='3AR_mock20')
        R_3BG_mock20 = models.IntegerField(null=True, blank=True, db_column='3BG_mock20')
        R_3BK_mock20 = models.IntegerField(null=True, blank=True, db_column='3BK_mock20')
        R_3BR_mock20 = models.IntegerField(null=True, blank=True, db_column='3BR_mcok20')
        R_GM_mock20= models.IntegerField(null=True, blank=True, db_column='GM_mock20')
        R_GMK_mock20 = models.IntegerField(null=True, blank=True, db_column='GMK_mock20')
        R_GMR_mock20 = models.IntegerField(null=True, blank=True, db_column='GMR_mock20')
        R_SCG_mock20 = models.IntegerField(null=True, blank=True, db_column='SCG_mock20')
        R_SCK_mock20 = models.IntegerField(null=True, blank=True, db_column='SCK_mock20')
        R_SCR_mock20 = models.IntegerField(null=True, blank=True, db_column='SCR_mock20')
        R_STG_mock20 = models.IntegerField(null=True, blank=True, db_column='STG_mock20')
        R_STK_mock20 = models.IntegerField(null=True, blank=True, db_column='STK_mock20')

                    # 1G_1gen20 to 1G_2extgen20
        R_1G_1gen20 = models.IntegerField(null=True, blank=True, db_column='1G_1gen20')
        R_1K_1gen20 = models.IntegerField(null=True, blank=True, db_column='1K_1gen20')
        R_1R_1gen20 = models.IntegerField(null=True, blank=True, db_column='1R_1gen20')
        R_2AG_1gen20 = models.IntegerField(null=True, blank=True, db_column='2AG_1gen20')
        R_2AK_1gen20 = models.IntegerField(null=True, blank=True, db_column='2AK_1gen20')
        R_2AR_1gen20 = models.IntegerField(null=True, blank=True, db_column='2AR_1gen20')
        R_2BG_1gen20 = models.IntegerField(null=True, blank=True, db_column='2BG_1gen20')
        R_2BK_1gen20 = models.IntegerField(null=True, blank=True, db_column='2BK_1gen20')
        R_2BR_1gen20 = models.IntegerField(null=True, blank=True, db_column='2BR_1gen20')
        R_3AG_1gen20 = models.IntegerField(null=True, blank=True, db_column='3AG_1gen20')
        R_3AK_1gen20 = models.IntegerField(null=True, blank=True, db_column='3AK_1gen20')
        R_3AR_1gen20 = models.IntegerField(null=True, blank=True, db_column='3AR_1gen20')
        R_3BG_1gen20 = models.IntegerField(null=True, blank=True, db_column='3BG_1gen20')
        R_3BK_1gen20 = models.IntegerField(null=True, blank=True, db_column='3BK_1gen20')
        R_3BR_1gen20= models.IntegerField(null=True, blank=True, db_column='3BR_1gen20')
        R_GM_1gen20= models.IntegerField(null=True, blank=True, db_column='GM_1gen20')
        R_GMK_1gen20 = models.IntegerField(null=True, blank=True, db_column='GMK_1gen20')
        R_GMR_1gen20 = models.IntegerField(null=True, blank=True, db_column='GMR_1gen20')
        R_SCG_1gen20= models.IntegerField(null=True, blank=True, db_column='SCG_1gen20')
        R_SCK_1gen20= models.IntegerField(null=True, blank=True, db_column='SCK_1gen20')
        R_SCR_1gen20 = models.IntegerField(null=True, blank=True, db_column='SCR_1gen20')
        R_STG_1gen20 = models.IntegerField(null=True, blank=True, db_column='STG_1gen20')
        R_STK_1gen20 = models.IntegerField(null=True, blank=True, db_column='STK_1gen20')
        R_STR_1gen20 = models.IntegerField(null=True, blank=True, db_column='STR_1gen20')

        # 1G_2gen21 to 1G_2gen21
        R_1G_2gen20 = models.IntegerField(null=True, blank=True, db_column='1G_2gen20')
        R_1K_2gen20 = models.IntegerField(null=True, blank=True, db_column='1K_2gen20')
        R_1R_2gen20 = models.IntegerField(null=True, blank=True, db_column='1R_2gen20')
        R_2AG_2gen20 = models.IntegerField(null=True, blank=True, db_column='2AG_2gen20')
        R_2AK_2gen20 = models.IntegerField(null=True, blank=True, db_column='2AK_2gen20')
        R_2AR_2gen20 = models.IntegerField(null=True, blank=True, db_column='2AR_2gen20')
        R_2BG_2gen20 = models.IntegerField(null=True, blank=True, db_column='2BG_2gen20')
        R_2BK_2gen20 = models.IntegerField(null=True, blank=True, db_column='2BK_2gen20')
        R_2BR_2gen20 = models.IntegerField(null=True, blank=True, db_column='2BR_2gen20')
        R_3AG_2gen20 = models.IntegerField(null=True, blank=True, db_column='3AG_2gen20')
        R_3AK_2gen20 = models.IntegerField(null=True, blank=True, db_column='3AK_2gen20')
        R_3AR_2gen20 = models.IntegerField(null=True, blank=True, db_column='3AR_2gen20')
        R_3BG_2gen20 = models.IntegerField(null=True, blank=True, db_column='3BG_2gen20')
        R_3BK_2gen20 = models.IntegerField(null=True, blank=True, db_column='3BK_2gen20')
        R_3BR_2gen20  = models.IntegerField(null=True, blank=True, db_column='3BR_2gen20')
        R_GM_2gen20= models.IntegerField(null=True, blank=True, db_column='GM_2gen20')
        R_GMK_2gen20 = models.IntegerField(null=True, blank=True, db_column='GMK_2gen20')
        R_GMR_2gen20 = models.IntegerField(null=True, blank=True, db_column='GMR_2gen20')
        R_SCG_2gen20 = models.IntegerField(null=True, blank=True, db_column='SCG_2gen20')
        R_SCK_2gen20 = models.IntegerField(null=True, blank=True, db_column='SCK_2gen20')
        R_SCR_2gen20 = models.IntegerField(null=True, blank=True, db_column='SCR_2gen20')
        R_STG_2gen20 = models.IntegerField(null=True, blank=True, db_column='STG_2gen20')
        R_STK_2gen20 = models.IntegerField(null=True, blank=True, db_column='STK_2gen20')
        R_STR_2gen20 = models.IntegerField(null=True, blank=True, db_column='STR_2gen20')

        # 1G_2extgen20 to 1G_2extgen20
        R_1G_2extgen20 = models.IntegerField(null=True, blank=True, db_column='1G_2extgen20')
        R_1K_2extgen20 = models.IntegerField(null=True, blank=True, db_column='1K_2extgen20')
        R_1R_2extgen20 = models.IntegerField(null=True, blank=True, db_column='1R_2extgen20')
        R_2AG_2extgen20 = models.IntegerField(null=True, blank=True, db_column='2AG_2extgen20')
        R_2AK_2extgen20 = models.IntegerField(null=True, blank=True, db_column='2AK_2extgen20')
        R_2AR_2extgen20 = models.IntegerField(null=True, blank=True, db_column='2AR_2extgen20')
        R_2BG_2extrgen20 = models.IntegerField(null=True, blank=True, db_column='2BG_2extgen20')
        R_2BK_2extgen20= models.IntegerField(null=True, blank=True, db_column='2BK_2extgen20')
        R_2BR_2extgen20 = models.IntegerField(null=True, blank=True, db_column='2BR_2extgen20')
        R_3AG_2extgen20 = models.IntegerField(null=True, blank=True, db_column='3AG_2extgen20')
        R_3AK_2extgen20 = models.IntegerField(null=True, blank=True, db_column='3AK_2extgen20')
        R_3AR_2extgen20 = models.IntegerField(null=True, blank=True, db_column='3AR_2extgen20')
        R_3BG_2extgen20 = models.IntegerField(null=True, blank=True, db_column='3BG_2extgen20')
        R_3BK_2extgen20 = models.IntegerField(null=True, blank=True, db_column='3BK_2extgen20')
        R_3BR_2extgen20 = models.IntegerField(null=True, blank=True, db_column='3BR_2extgen20')
        R_GM_2extgen20= models.IntegerField(null=True, blank=True, db_column='GM_2extgen20')
        R_GMK_2extgen20 = models.IntegerField(null=True, blank=True, db_column='GMK_2extgen20')
        R_GMR_2extgen20 = models.IntegerField(null=True, blank=True, db_column='GMR_2extgen20')
        R_SCG_2extgen20 = models.IntegerField(null=True, blank=True, db_column='SCG_2extgen20')
        R_SCK_2extgen20 = models.IntegerField(null=True, blank=True, db_column='SCK_2extgen20')
        R_SCR_2extgen20 = models.IntegerField(null=True, blank=True, db_column='SCR_2extgen20')
        R_STG_2extgen20 = models.IntegerField(null=True, blank=True, db_column='STG_2extgen20')
        R_STK_2extgen20 = models.IntegerField(null=True, blank=True, db_column='STK_2extgen20')

    

        class Meta:
            verbose_name = "cutoffrank"
            verbose_name_plural = "cutoffranks"
        def __str__(self):
             excluded_fields = ['id']  # Example: Exclude 'id'
             field_values = [
                 f"{field.name}: {getattr(self, field.name)}"
                 for field in self._meta.fields if field.name not in excluded_fields
             ]
             return ", ".join(field_values)
        

class College_data(models.Model):
    College_code = models.CharField(max_length=5,null=True, blank=True)  
    CollegeRankings = models.CharField(max_length=255,null=True, blank=True)
    college_name = models.CharField(max_length=255,null=True, blank=True)
    Location = models.CharField(max_length=100,null=True, blank=True)
    code_branch = models.CharField(max_length=100,null=True, blank=True)
    Accredation = models.CharField(max_length=100,null=True, blank=True)
    Course_Offered = models.CharField(max_length=100,null=True, blank=True)
    KCET_Cutoff_Rank = models.IntegerField(null=True, blank=True)
    course_fee = models.IntegerField(null=True, blank=True)
    Placement = models.CharField(max_length=100,null=True, blank=True)
    userrating = models.CharField(max_length=100, null=True, blank=True)
    branchss = models.CharField(max_length=50,null=True, blank=True)
    def __str__(self):
            return self.college_name
class seatmatrix(models.Model):
        College_Code = models.CharField(max_length=255, null=True, blank=True, db_column='College_code')
        Branch = models.CharField(max_length=255, null=True, blank=True, db_column='college_Namess')
        collegename  = models.CharField(max_length=512, null=True, blank=True, db_column='branchss')
        CODE_BRANCH = models.CharField(max_length=255, null=True, blank=True, db_column='code_branch')
        seats_1G = models.IntegerField(null=True, blank=True, db_column='1G')
        seats_1K = models.IntegerField(null=True,blank=True,db_column='1K')
        seats_1R = models.IntegerField(null=True,blank=True,db_column='1R')
        seats_2AG = models.IntegerField(null=True, blank=True, db_column='2AG')
        seats_2AK = models.IntegerField(null=True,blank=True,db_column='2AK')
        seats_2AR =models.IntegerField(null=True,blank=True,db_column='2AR')
        seats_2BG = models.IntegerField(null=True, blank=True, db_column='2BG')
        seats_2BK = models.IntegerField(null=True,blank=True,db_column='2BK')
        seats_2BR =models.IntegerField(null=True,blank=True,db_column='2BR')
        seats_3AG = models.IntegerField(null=True, blank=True, db_column='3AG')
        seats_3AK = models.IntegerField(null=True,blank=True,db_column='3AK')
        seats_3AR =models.IntegerField(null=True,blank=True,db_column='3AR')
        seats_3BG = models.IntegerField(null=True, blank=True, db_column='3BG')
        seats_3BK = models.IntegerField(null=True,blank=True,db_column='3BK')
        seats_3BR =models.IntegerField(null=True,blank=True,db_column='3BR')
        seats_GM = models.IntegerField(null=True, blank=True, db_column='GM')
        seats_GMK = models.IntegerField(null=True,blank=True,db_column='GMK')
        seats_GMR =models.IntegerField(null=True,blank=True,db_column='GMR')
        seats_SCG = models.IntegerField(null=True, blank=True, db_column='SCG')
        seats_SCK = models.IntegerField(null=True,blank=True,db_column='SCK')
        seats_SCR =models.IntegerField(null=True,blank=True,db_column='SCR')
        seats_STG = models.IntegerField(null=True, blank=True, db_column='STG')
        seats_STK = models.IntegerField(null=True,blank=True,db_column='STK')
        seats_STR =models.IntegerField(null=True,blank=True,db_column='STR')
        seats_SNQ=models.IntegerField(null=True,blank=True,db_column='SNQ')
        TOTAL = models.IntegerField(null=True,blank=True,db_column='TOTAL')
      
        
        class Meta:
            verbose_name = "seatmatrix"
            verbose_name_plural = "seatmatrixs"

        def __str__(self):
             excluded_fields = ['id']  # Example: Exclude 'id'
             field_values = [
                 f"{field.name}: {getattr(self, field.name)}"
                 for field in self._meta.fields if field.name not in excluded_fields
             ]
             return ", ".join(field_values)
class ContactQuery(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.email}"
class ApprovedGmail(models.Model):
    email = models.EmailField(unique=True)
    approved = models.BooleanField(default=False)

    def __str__(self):
        return self.email