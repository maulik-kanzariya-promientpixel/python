from googletrans import Translator
translator = Translator()


def translate(lang,file_text):
     try:
        if(lang == 2 ):
            result = translator.translate(file_text, dest="hi")
            return result.text
        elif (lang == 3 ):
            result = translator.translate(file_text, dest="gu")
            return result.text
        elif(lang == 4 ):
            result = translator.translate(file_text, dest="zh-cn")
            return result.text
        else:
            result = translator.translate(file_text, dest="en")
            return result.text
     except:
        print("error duting translation plaease try again later !!!")
     