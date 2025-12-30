def findDecision(obj): #obj[0]: X1, obj[1]: X2, obj[2]: X3, obj[3]: X4, obj[4]: X5, obj[5]: X6, obj[6]: X7, obj[7]: X8, obj[8]: X9, obj[9]: X10, obj[10]: X11, obj[11]: X12, obj[12]: X13, obj[13]: X14, obj[14]: X15, obj[15]: X16
   # {"feature": "X16", "instances": 3171, "metric_value": 0.3569, "depth": 1}
   if obj[15]>-7.378114159571113:
      # {"feature": "X15", "instances": 2224, "metric_value": 0.2435, "depth": 2}
      if obj[14]<=12.552607913669064:
         # {"feature": "X11", "instances": 1623, "metric_value": 0.1129, "depth": 3}
         if obj[10]>-33.46296721668139:
            # {"feature": "X7", "instances": 1511, "metric_value": 0.0736, "depth": 4}
            if obj[6]<=16.306299077868772:
               # {"feature": "X6", "instances": 1440, "metric_value": 0.0341, "depth": 5}
               if obj[5]>-40.5294340656182:
                  return '1'
               elif obj[5]<=-40.5294340656182:
                  return '0'
               else:
                  return '1'
            elif obj[6]>16.306299077868772:
               # {"feature": "X8", "instances": 71, "metric_value": 0.1992, "depth": 5}
               if obj[7]>6.096970368915869:
                  return '0'
               elif obj[7]<=6.096970368915869:
                  return '1'
               else:
                  return '0'
            else:
               return '1'
         elif obj[10]<=-33.46296721668139:
            return '0'
         else:
            return '1'
      elif obj[14]>12.552607913669064:
         # {"feature": "X14", "instances": 601, "metric_value": 0.2437, "depth": 3}
         if obj[13]<=44.722129783693845:
            # {"feature": "X11", "instances": 339, "metric_value": 0.3127, "depth": 4}
            if obj[10]>-16.68731563421829:
               # {"feature": "X6", "instances": 212, "metric_value": 0.4256, "depth": 5}
               if obj[5]<=37.99562154118919:
                  return '1'
               elif obj[5]>37.99562154118919:
                  return '0'
               else:
                  return '1'
            elif obj[10]<=-16.68731563421829:
               return '0'
            else:
               return '0'
         elif obj[13]>44.722129783693845:
            return '0'
         else:
            return '0'
      else:
         return '1'
   elif obj[15]<=-7.378114159571113:
      # {"feature": "X15", "instances": 947, "metric_value": 0.1459, "depth": 2}
      if obj[14]<=-5.3843713555489:
         # {"feature": "X14", "instances": 820, "metric_value": 0.0757, "depth": 3}
         if obj[13]<=-7.1046964963667065:
            # {"feature": "X13", "instances": 690, "metric_value": 0.0167, "depth": 4}
            if obj[12]<=-10.689470500387088:
               # {"feature": "X9", "instances": 584, "metric_value": 0.0034, "depth": 5}
               if obj[8]<=-22.871575342465754:
                  return '0'
               elif obj[8]>-22.871575342465754:
                  return '0'
               else:
                  return '0'
            elif obj[12]>-10.689470500387088:
               # {"feature": "X12", "instances": 106, "metric_value": 0.0719, "depth": 5}
               if obj[11]>0.5134889859774354:
                  return '0'
               elif obj[11]<=0.5134889859774354:
                  return '0'
               else:
                  return '0'
            else:
               return '0'
         elif obj[13]>-7.1046964963667065:
            # {"feature": "X13", "instances": 130, "metric_value": 0.2364, "depth": 4}
            if obj[12]>-14.2348458343629:
               # {"feature": "X12", "instances": 112, "metric_value": 0.1755, "depth": 5}
               if obj[11]>-15.615494788293354:
                  return '0'
               elif obj[11]<=-15.615494788293354:
                  return '1'
               else:
                  return '0'
            elif obj[12]<=-14.2348458343629:
               # {"feature": "X1", "instances": 18, "metric_value": 0.0, "depth": 5}
               if obj[0]<=-2:
                  return '1'
               elif obj[0]>-2:
                  return '0'
               else:
                  return '1'
            else:
               return '0'
         else:
            return '0'
      elif obj[14]>-5.3843713555489:
         # {"feature": "X14", "instances": 127, "metric_value": 0.2691, "depth": 3}
         if obj[13]<=23.133858267716537:
            # {"feature": "X7", "instances": 79, "metric_value": 0.2653, "depth": 4}
            if obj[6]>-38.664638367374856:
               # {"feature": "X11", "instances": 67, "metric_value": 0.1612, "depth": 5}
               if obj[10]>-18.30286501410523:
                  return '1'
               elif obj[10]<=-18.30286501410523:
                  return '0'
               else:
                  return '1'
            elif obj[6]<=-38.664638367374856:
               return '0'
            else:
               return '1'
         elif obj[13]>23.133858267716537:
            return '0'
         else:
            return '0'
      else:
         return '0'
   else:
      return '1'
