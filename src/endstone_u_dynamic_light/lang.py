import os
import json


def load_lang(lang_dir: str) -> dict:
    zh_CN_lang_file_path = os.path.join(lang_dir, 'zh_CN.json')
    en_US_lang_file_path = os.path.join(lang_dir, 'en_US.json')
    zh_TW_lang_file_path = os.path.join(lang_dir, 'zh_TW.json')

    if not os.path.exists(zh_CN_lang_file_path):
        zh_CN = {
            'form.textinput.label': '当前光刷新间隔',
            'form.textinput.placeholder': '请输入一个正整数...',
            'form.submit_button': '重载',
            'reload.message.fail': '表单解析错误, 请按提示正确填写...',
            'reload.message.success': '重载配置文件成功...',
            'switch.message.fail_1': '你的主手上没有物品...',
            'switch.message.fail_2': '此物品不能被切换至副手...',
            'switch.message.fail_3': '以下物品可被切换至副手',
            'switch.message.success': '将物品切换至副手成功...'
        }
        with open(zh_CN_lang_file_path, 'w', encoding='utf-8') as f:
            json_str = json.dumps(zh_CN, indent=4, ensure_ascii=False)
            f.write(json_str)

    if not os.path.exists(en_US_lang_file_path):
        en_US = {
            'form.textinput.label': 'The current light refresh interval',
            'form.textinput.placeholder': 'Input a positive integer...',
            'form.submit_button': 'Reload',
            'reload.message.fail': 'The form is parsed incorrectly, please follow the prompts to fill in correctly...',
            'reload.message.success': 'Successfully reloaded configurations...',
            'switch.message.fail_1': 'You have no item(s) in your main hand...',
            'switch.message.fail_2': 'This item cannot be switched to offhand...',
            'switch.message.fail_3': 'The following items are allowed to be switched to offhand',
            'switch.message.success': 'Successfully switched items to offhand...'
        }
        with open(en_US_lang_file_path, 'w', encoding='utf-8') as f:
            json_str = json.dumps(en_US, indent=4, ensure_ascii=False)
            f.write(json_str)

    if not os.path.exists(zh_TW_lang_file_path):
        zh_TW = {
            'form.textinput.label': '目前的動態光源刷新間隔',
            'form.textinput.placeholder': '請輸入一個正整數...',
            'form.submit_button': '重新載入',
            'reload.message.fail': '表單解析錯誤，請按照提示正確填寫...',
            'reload.message.success': '成功重新載入設定檔...',
            'switch.message.fail_1': '你的主手上沒有物品...',
            'switch.message.fail_2': '此物品不能切換至副手...',
            'switch.message.fail_3': '以下物品可以切換至副手',
            'switch.message.success': '成功將物品切換至副手...'
        }
        with open(zh_TW_lang_file_path, 'w', encoding='utf-8') as f:
            json_str = json.dumps(zh_TW, indent=4, ensure_ascii=False)
            f.write(json_str)

    lang_data = {}

    for lang in os.listdir(lang_dir):
        lang_name = lang.strip('.json')

        lang_file_path = os.path.join(lang_dir, lang)

        with open(lang_file_path, 'r', encoding='utf-8') as f:
            lang_data[lang_name] = json.loads(f.read())

    return lang_data

