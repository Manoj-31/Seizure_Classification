def findDecision(obj): #obj[0]: X1, obj[1]: X2, obj[2]: X3, obj[3]: X4, obj[4]: X5, obj[5]: X6, obj[6]: X7, obj[7]: X8, obj[8]: X9, obj[9]: X10, obj[10]: X11, obj[11]: X12, obj[12]: X13, obj[13]: X14, obj[14]: X15, obj[15]: X16
   # {"feature": "X15", "instances": 3171, "metric_value": 0.9998, "depth": 1}
   if obj[14]>-57.84549396013115:
      # {"feature": "X16", "instances": 2757, "metric_value": 0.9788, "depth": 2}
      if obj[15]<=40.99762517237436:
         # {"feature": "X7", "instances": 2434, "metric_value": 0.9218, "depth": 3}
         if obj[6]>-43.39371214175963:
            # {"feature": "X9", "instances": 2175, "metric_value": 0.8236, "depth": 4}
            if obj[8]<=31.935839167088346:
               # {"feature": "X11", "instances": 1989, "metric_value": 0.6984, "depth": 5}
               if obj[10]>-26.006645489488417:
                  return '1'
               elif obj[10]<=-26.006645489488417:
                  return '0'
               else:
                  return '1'
            elif obj[8]>31.935839167088346:
               return '0'
            else:
               return '1'
         elif obj[6]<=-43.39371214175963:
            return '0'
         else:
            return '1'
      elif obj[15]>40.99762517237436:
         return '0'
      else:
         return '1'
   elif obj[14]<=-57.84549396013115:
      return '0'
   else:
      return '1'
