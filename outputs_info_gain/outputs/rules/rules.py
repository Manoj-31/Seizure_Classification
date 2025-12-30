def findDecision(obj): #obj[0]: X1, obj[1]: X2, obj[2]: X3, obj[3]: X4, obj[4]: X5, obj[5]: X6, obj[6]: X7, obj[7]: X8, obj[8]: X9, obj[9]: X10, obj[10]: X11, obj[11]: X12, obj[12]: X13, obj[13]: X14, obj[14]: X15, obj[15]: X16
   # {"feature": "X16", "instances": 3171, "metric_value": 0.9998, "depth": 1}
   if obj[15]>-7.378114159571113:
      # {"feature": "X15", "instances": 2224, "metric_value": 0.9006, "depth": 2}
      if obj[14]<=12.552607913669064:
         # {"feature": "X11", "instances": 1623, "metric_value": 0.5558, "depth": 3}
         if obj[10]>-33.46296721668139:
            # {"feature": "X7", "instances": 1511, "metric_value": 0.3464, "depth": 4}
            if obj[6]<=16.306299077868772:
               # {"feature": "X6", "instances": 1440, "metric_value": 0.1972, "depth": 5}
               if obj[5]>-40.5294340656182:
                  return '1'
               elif obj[5]<=-40.5294340656182:
                  return '0'
               else:
                  return '1'
            elif obj[6]>16.306299077868772:
               # {"feature": "X8", "instances": 71, "metric_value": 0.7941, "depth": 5}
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
         # {"feature": "X14", "instances": 601, "metric_value": 0.6758, "depth": 3}
         if obj[13]<=44.722129783693845:
            # {"feature": "X11", "instances": 339, "metric_value": 0.8996, "depth": 4}
            if obj[10]>-16.68731563421829:
               # {"feature": "X6", "instances": 212, "metric_value": 0.9999, "depth": 5}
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
      # {"feature": "X14", "instances": 947, "metric_value": 0.4666, "depth": 2}
      if obj[13]>-48.0337909186906:
         # {"feature": "X15", "instances": 497, "metric_value": 0.6997, "depth": 3}
         if obj[14]>-21.927565392354126:
            # {"feature": "X7", "instances": 261, "metric_value": 0.9428, "depth": 4}
            if obj[6]>-17.590038314176244:
               # {"feature": "X11", "instances": 168, "metric_value": 0.9898, "depth": 5}
               if obj[10]<=14.244047619047619:
                  return '1'
               elif obj[10]>14.244047619047619:
                  return '0'
               else:
                  return '1'
            elif obj[6]<=-17.590038314176244:
               return '0'
            else:
               return '0'
         elif obj[14]<=-21.927565392354126:
            return '0'
         else:
            return '0'
      elif obj[13]<=-48.0337909186906:
         return '0'
      else:
         return '0'
   else:
      return '1'
