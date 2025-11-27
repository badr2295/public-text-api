from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
import uvicorn

# اسم الملف النصي الذي سيتم تخزين البيانات فيه
DATA_FILE = "data.txt"

# تهيئة تطبيق FastAPI
app = FastAPI(
    title="Public Text File API",
    description="API تسمح لأي شخص بإضافة نص إلى ملف نصي وقراءة محتواه.",
    version="1.0.0"
)

# نموذج البيانات لطلب الإضافة
class TextEntry(BaseModel):
    text: str

# التأكد من وجود الملف النصي عند بدء التشغيل
@app.on_event("startup")
async def startup_event():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            f.write("# هذا هو الملف النصي العام للمشروع.\n")
            f.write("# يمكن لأي شخص إضافة سطر جديد عبر واجهة برمجة التطبيقات (API).\n\n")

# نقطة نهاية (Endpoint) لإضافة نص جديد
@app.post("/add_text")
async def add_text(entry: TextEntry):
    """
    إضافة سطر جديد من النص إلى الملف النصي.
    """
    if not entry.text.strip():
        raise HTTPException(status_code=400, detail="النص لا يمكن أن يكون فارغًا.")
    
    # إضافة النص مع سطر جديد في النهاية
    with open(DATA_FILE, "a", encoding="utf-8") as f:
        f.write(entry.text.strip() + "\n")
    
    return {"message": "تمت إضافة النص بنجاح", "added_text": entry.text.strip()}

# نقطة نهاية (Endpoint) لقراءة محتوى الملف النصي
@app.get("/get_text")
async def get_text():
    """
    قراءة وعرض محتوى الملف النصي بالكامل.
    """
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            content = f.read()
        return {"content": content}
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="الملف النصي غير موجود.")

# نقطة نهاية (Endpoint) للتحقق من حالة التشغيل
@app.get("/")
async def root():
    return {"status": "running", "service": "Public Text File API"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
