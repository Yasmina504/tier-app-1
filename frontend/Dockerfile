FROM nginx:alpine

# نسخ ملفات الـ build
COPY build /usr/share/nginx/html

# نسخ nginx.conf جوه مكانه الصح
COPY nginx.conf /etc/nginx/conf.d/default.conf

# تعديل الصلاحيات عشان nginx يقدر يقراه
RUN chmod 644 /etc/nginx/conf.d/default.conf

EXPOSE 80

