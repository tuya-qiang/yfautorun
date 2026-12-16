#!/bin/sh
BP="/system/priv-app/BdPrivacy"
#解锁原车安装第三方应用限制
if [ -e $BP ];then
mount -o remount rw /system
rm -rf $BP
reboot
fi
# 允许TCP 5555端口入站
iptables -A INPUT -p tcp --dport 5555 -j ACCEPT
# 设置adb监听5555端口
setprop service.adb.tcp.port 5555
# 重启adbd服务
stop adbd
start adbd