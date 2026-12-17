# Chapter-2-Network-Communication-Protocols-
# บทที่ 2: โพรโทคอลการสื่อสารในเครือข่าย

**รายวิชา:** Network Programming

**เสนอ:** อาจารย์สุพล เผือกนำผล

**จัดทำโดย:** ณัฐนพงษ์ ทวีธรรม รหัสนักศึกษา 6814952003

## แบบฝึกหัดที่ 1: Web Server (HTTP)
Web server ด้วย Python รันใน Docker รองรับ GET และ POST

```bash
cd simple-web-server
docker compose up --build -d
```
ทดสอบที่ http://localhost:8000/?msg=hello

![ผล GET](images/001.png)

เมื่อส่ง `msg=hello` ผ่าน URL หน้าเว็บแสดงคำว่า hello

![ผล POST](images/002.png)

ไฟล์ `client.py` ใช้ไลบรารี `requests` ส่งคำขอแบบ GET และ POST ไปยัง server

## แบบฝึกหัดที่ 2: UDP Client และ Server

```bash
cd udp-communication
docker compose up --build
```

![ผล UDP](images/003.png)

Client ส่งข้อความไปยัง Server ที่พอร์ต 8080 และได้รับคำตอบ Received your message! โดย UDP ไม่ต้องสร้างการเชื่อมต่อก่อนส่ง

## โจทย์เพิ่มเติม: Flask Web App
เว็บฟอร์มรับข้อความด้วย POST แสดงผล และบันทึกลง `log.txt`

```bash
cd flask-docker-homework
docker compose up --build -d
docker compose exec web_app cat log.txt
```

![หน้าฟ
