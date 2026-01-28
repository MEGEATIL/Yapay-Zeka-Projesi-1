#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import sys

print('=== ngrok Kurulumu ===\n')

authtoken = input('ngrok authtoken girin (https://dashboard.ngrok.com/auth/your-authtoken):\n> ')

if authtoken.strip():
    if sys.platform == 'win32':
        os.system(f'ngrok config add-authtoken {authtoken}')
    else:
        os.system(f'ngrok config add-authtoken {authtoken}')
    
    print('\n[OK] ngrok authtoken kaydedildi!')
else:
    print('[ERROR] Token girmediniz')
