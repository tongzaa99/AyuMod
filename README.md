# AyuGram Desktop Win64 Builder (Background Media Preload)

ชุดไฟล์สำหรับสั่ง **GitHub Actions** คอมไพล์ `AyuGram.exe` (Windows 64-bit) เวอร์ชันที่เพิ่มฟีเจอร์ **Preload Media in Background** + ปุ่มเปิด-ปิดใน Settings โดยไม่ต้องลง Visual Studio ในเครื่อง

## วิธีใช้งาน (3 ขั้นตอน)

1. สร้าง Repository ใหม่บน GitHub (Public หรือ Private ก็ได้ — แนะนำ Public เพราะได้นาที GitHub Actions ฟรีไม่จำกัด)
2. อัปโหลดไฟล์ทั้งหมดในโฟลเดอร์ `ayugram-preload-builder` นี้ขึ้น Repository นั้น (โดยคงโครงสร้าง `.github/workflows/build-win64.yml` และ `apply_preload_patch.py`)
   - หรือใช้คำสั่ง Git จากในโฟลเดอร์นี้:
     ```powershell
     git init
     git add .
     git commit -m "Add AyuGram preload media builder"
     git branch -M main
     git remote add origin https://github.com/<username>/<repo-name>.git
     git push -u origin main
     ```
3. ไปที่แท็บ **Actions** บน GitHub → เลือก **Build AyuGram Desktop Win64 (Preload Media)** → กด **Run workflow**
   - **หมายเหตุรอบแรก:** ขั้น `Prepare Windows x64 Libraries` ต้องคอมไพล์ Qt/FFmpeg/WebRTC จำนวนมาก หากชนเวลา 270 นาที ระบบจะ **บันทึกแคชส่วนที่เสร็จแล้วไว้ให้อัตโนมัติ** แค่กด **Re-run failed jobs** อีกครั้งมันจะทำต่อจากจุดเดิมจนเสร็จ และรอบถัดๆ ไปจะดึงจากแคชเร็วมาก
4. เมื่อ Build เสร็จ ดาวน์โหลดไฟล์ `AyuGram-win64-preload-portable` จากส่วน **Artifacts** แตกไฟล์แล้วเปิด `AyuGram.exe` ใช้งานได้เลย
   - สามารถเปิด-ปิดฟีเจอร์นี้ได้ที่ **Settings → AyuGram Preferences → AyuGram → Preload Media in Background**
