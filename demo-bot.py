# ============================================
# 🎪 بوت جمل المجنون - النموذج التجريبي
# ============================================
# 🤖 هذا نموذج أولي يعرض قدرات البوت
# 🚀 يمكن تطويره إلى بوت حقيقي يتحكم في اللعبة

import random
import time
from typing import List, Dict

class CamelBotDemo:
    def __init__(self):
        self.rows = 6
        self.cols = 6
        self.cards = ['🐪', '🌟', '🌵', '🏜️', '🌙']
        self.board = []
        self.score = 0
        self.moves = 0
        self.start_time = 0
        
    def create_board(self) -> List[List[str]]:
        """إنشاء لوحة لعبة عشوائية"""
        print("🎴 جاري إنشاء لوحة اللعبة...")
        self.board = []
        for i in range(self.rows):
            row = [random.choice(self.cards) for _ in range(self.cols)]
            self.board.append(row)
        return self.board
    
    def display_board(self):
        """عرض اللوحة الحالية"""
        print("\n" + "═" * 50)
        print("🎴 لوحة لعبة جمل المجنون:")
        print("═" * 50)
        for i, row in enumerate(self.board):
            print(f"{i} │ {' '.join(row)}")
        print("═" * 50)
    
    def find_all_matches(self) -> List[Dict]:
        """البحث عن جميع المطابقات المتاحة"""
        matches = []
        
        # البحث الأفقي
        for i in range(self.rows):
            j = 0
            while j < self.cols - 2:
                if self.board[i][j] == self.board[i][j+1] == self.board[i][j+2]:
                    length = 3
                    while j + length < self.cols and self.board[i][j] == self.board[i][j+length]:
                        length += 1
                    matches.append({
                        'type': 'أفقي',
                        'row': i,
                        'col': j,
                        'length': length,
                        'card': self.board[i][j],
                        'score': length * 10
                    })
                    j += length
                else:
                    j += 1
        
        # البحث العمودي
        for j in range(self.cols):
            i = 0
            while i < self.rows - 2:
                if self.board[i][j] == self.board[i+1][j] == self.board[i+2][j]:
                    length = 3
                    while i + length < self.rows and self.board[i][j] == self.board[i+length][j]:
                        length += 1
                    matches.append({
                        'type': 'عمودي', 
                        'row': i,
                        'col': j,
                        'length': length,
                        'card': self.board[i][j],
                        'score': length * 10
                    })
                    i += length
                else:
                    i += 1
        
        return matches
    
    def make_move(self, match: Dict) -> bool:
        """تنفيذ حركة على اللوحة"""
        print(f"🎯 executing: {match['type']} at ({match['row']},{match['col']}) - {match['length']} cards")
        
        if match['type'] == 'أفقي':
            for j in range(match['col'], match['col'] + match['length']):
                self.board[match['row']][j] = '🔄'
        else:
            for i in range(match['row'], match['row'] + match['length']):
                self.board[i][match['col']] = '🔄'
        
        # عرض اللوحة بعد الإزالة
        self.display_board()
        time.sleep(1)
        
        # تطبيق الجاذبية
        self.apply_gravity()
        # ملء الفراغات
        self.fill_empty_spaces()
        
        # تحديث النقاط
        self.score += match['score']
        self.moves += 1
        
        return True
    
    def apply_gravity(self):
        """تطبيق الجاذبية - سقوط الكروت"""
        print("🔄 تطبيق الجاذبية...")
        for j in range(self.cols):
            column_cards = []
            for i in range(self.rows-1, -1, -1):
                if self.board[i][j] not in [' ', '🔄']:
                    column_cards.append(self.board[i][j])
            
            # إعادة تعبئة العمود
            for i in range(self.rows-1, -1, -1):
                if column_cards:
                    self.board[i][j] = column_cards.pop(0)
                else:
                    self.board[i][j] = ' '
        
        self.display_board()
        time.sleep(1)
    
    def fill_empty_spaces(self):
        """ملء الفراغات بكروت جديدة"""
        print("🆕 ملء الفراغات بكروت جديدة...")
        for i in range(self.rows):
            for j in range(self.cols):
                if self.board[i][j] in [' ', '🔄']:
                    self.board[i][j] = random.choice(self.cards)
    
    def smart_bot_move(self):
        """البوت الذكي - يختار أفضل حركة"""
        matches = self.find_all_matches()
        
        if not matches:
            print("❌ لا توجد حركات متاحة!")
            return False
        
        # اختيار أكبر مطابقة
        best_match = max(matches, key=lambda x: x['length'])
        
        print(f"🤖 البوت يختار: {best_match['type']} في ({best_match['row']},{best_match['col']})")
        print(f"🎯 سيتم إزالة {best_match['length']} كروت - {best_match['score']} نقطة")
        
        self.make_move(best_match)
        return True
    
    def run_demo(self, total_moves: int = 10):
        """تشغيل عرض توضيحي للبوت"""
        print("🚀 بدء العرض التوضيحي للبوت!")
        self.start_time = time.time()
        
        # إنشاء اللوحة
        self.create_board()
        self.display_board()
        
        input("\n🎮 اضغط Enter لبدء تشغيل البوت...")
        
        for move in range(1, total_moves + 1):
            print(f"\n🔄 الحركة رقم {move}:")
            
            if not self.smart_bot_move():
                break
            
            print(f"🏆 النقاط: {self.score} | الحركات: {self.moves}")
            time.sleep(1.5)
        
        self.show_results()
    
    def show_results(self):
        """عرض النتائج النهائية"""
        total_time = time.time() - self.start_time
        
        print("\n" + "⭐" * 50)
        print("🏆 النتائج النهائية للعرض التوضيحي!")
        print("⭐" * 50)
        print(f"🎯 النقاط الإجمالية: {self.score}")
        print(f"🔄 عدد الحركات: {self.moves}")
        print(f"⏱️ الوقت المستغرق: {total_time:.2f} ثانية")
        print(f"⚡ الكفاءة: {self.score/total_time if total_time > 0 else 0:.2f} نقطة/ثانية")
        print("\n💡 ملاحظة: هذا نموذج توضيحي. النسخة النهائية ستتحكم في اللعبة الحقيقية!")
        print("⭐" * 50)

# التشغيل التلقائي عند تنفيذ الملف
if __name__ == "__main__":
    print("🎪 مرحباً بك في نموذج بوت جمل المجنون!")
    print("🤖 هذا عرض توضيحي لإمكانيات البوت الذكي")
    
    bot = CamelBotDemo()
    bot.run_demo(total_moves=8)