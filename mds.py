import streamlit as st
import pandas as pd
import json
import os

# 스트림릿 UI 기본 설정 (최상단 배치 필수)
st.set_page_config(page_title="McDonald's 영양 분석", layout="wide", page_icon="🍔")

# 1. 맥도날드 제품 데이터 (이미지 카테고리 기준으로 재매핑 및 확장)

menu_data = [

    # --- 버거 (Burgers) ---

    {"menu": "맥앤치즈 스파이시 치킨", "category": "버거", "kcal": 631, "protein": 25, "sodium": 1555, "allergy": ["난류", "우유", "대두", "밀", "닭고기", "돼지고기", "토마토"], "ingredients": ["양상추", "토마토", "치폴레마요 소스", "맥앤치즈 소스"]},
    {"menu": "맥앤치즈 더블 비프", "category": "버거", "kcal": 588, "protein": 26, "sodium": 1168, "allergy": ["난류", "우유", "대두", "밀", "쇠고기", "돼지고기", "토마토"], "ingredients": ["양파", "양상추", "토마토", "치폴레마요 소스", "맥앤치즈 소스"]},
    {"menu": "빅맥", "category": "버거", "kcal": 582, "protein": 27, "sodium": 902, "allergy": ["난류", "우유", "대두", "밀", "쇠고기"], "ingredients": ["피클", "양파", "치즈", "양상추", "빅맥 소스"]},
    {"menu": "더블 맥스파이시 상하이 버거", "category": "버거", "kcal": 867, "protein": 38, "sodium": 1640, "allergy": ["난류", "대두", "밀", "닭고기", "토마토"], "ingredients": ["양상추", "토마토", "화이트마요 소스"]},
    {"menu": "맥스파이시 상하이 버거", "category": "버거", "kcal": 528, "protein": 22, "sodium": 952, "allergy": ["난류", "우유", "대두", "밀", "닭고기", "토마토"], "ingredients": ["양상추", "토마토", "화이트마요 소스"]},
    {"menu": "1955 버거", "category": "버거", "kcal": 572, "protein": 29, "sodium": 930, "allergy": ["쇠고기", "돼지고기", "난류", "대두", "밀", "우유", "토마토"], "ingredients": ["양파", "베이컨", "양상추", "토마토", "케찹", "스페셜 스모키 소스"]},
    {"menu": "더블 쿼터파운더 치즈", "category": "버거", "kcal": 770, "protein": 50, "sodium": 1151, "allergy": ["우유", "대두", "밀", "쇠고기", "토마토"], "ingredients": ["피클", "양파", "치즈", "케찹", "머스타드"]},
    {"menu": "쿼터파운더 치즈", "category": "버거", "kcal": 536, "protein": 31, "sodium": 966, "allergy": ["우유", "대두", "밀", "쇠고기"], "ingredients": ["피클", "양파", "치즈", "케찹", "머스타드"]},
    {"menu": "맥크리스피 디럭스", "category": "버거", "kcal": 578, "protein": 23, "sodium": 1279, "allergy": ["쇠고기", "닭고기", "난류", "우유", "대두", "밀", "토마토"], "ingredients": ["양파", "양상추", "토마토", "화이트마요 소스", "스페셜 스모키 소스"]},
    {"menu": "맥크리스피 클래식", "category": "버거", "kcal": 567, "protein": 23, "sodium": 1296, "allergy": ["쇠고기", "닭고기", "난류", "우유", "대두", "밀", "토마토"], "ingredients": ["양파", "양상추", "토마토", "화이트마요 소스", "스페셜 스모키 소스"]},
    {"menu": "베이컨 토마토 디럭스", "category": "버거", "kcal": 570, "protein": 29, "sodium": 933, "allergy": ["쇠고기", "돼지고기", "난류", "우유", "대두", "밀", "토마토"], "ingredients": ["양파","치즈", "베이컨", "양상추", "토마토", "화이트마요 소스", "칠리 소스"]},
    {"menu": "맥치킨 모짜렐라", "category": "버거", "kcal": 735, "protein": 29,"sodium": 1870, "allergy": ["닭고기", "난류", "우유", "대두", "밀", "토마토"], "ingredients": ["양상추", "화이트마요 소스", "아라비아따 소스"]},
    {"menu": "맥치킨", "category": "버거", "kcal": 515, "protein": 19, "sodium": 1148, "allergy": ["닭고기", "난류", "대두", "밀"], "ingredients": ["양상추", "화이트마요 소스"]},
    {"menu": "불고기 버거", "category": "버거", "kcal": 408, "protein": 14, "sodium": 670, "allergy": ["돼지고기", "대두", "밀", "난류", "조개", "굴"], "ingredients": ["양상추", "불고기소스", "화이트마요 소스"]},
    {"menu": "더블 불고기 버거", "category": "버거", "kcal": 635, "protein": 26, "sodium": 997, "allergy": ["돼지고기", "대두", "밀", "난류", "조개", "굴", "우유"], "ingredients": ["치즈", "양상추", "불고기소스", "화이트마요 소스"]},
    {"menu": "슈비 버거", "category": "버거", "kcal": 573, "protein": 22, "sodium": 951, "allergy": ["쇠고기", "우유", "대두", "밀", "난류", "토마토", "새우", "굴"], "ingredients": ["양파","양상추", "토마토", "스파이시 어니언 소스"]},
    {"menu": "슈슈 버거", "category": "버거", "kcal": 431, "protein": 15, "sodium": 758, "allergy": ["쇠고기", "우유", "대두", "밀", "난류", "토마토", "새우", "굴"], "ingredients": ["양파", "양상추", "토마토", "스파이시 어니언 소스"]},
    {"menu": "토마토 치즈 비프 버거", "category": "버거", "kcal": 402, "protein": 18, "sodium": 682, "allergy": ["쇠고기", "대두", "밀", "난류", "우유", "토마토", "밀"], "ingredients": ["양파", "치즈", "양상추", "토마토", "케찹", "머스타드","화이트마요 소스"]},
    {"menu": "치즈버거", "category": "버거", "kcal": 318, "protein": 16, "sodium": 612, "allergy": ["우유", "대두", "밀", "쇠고기", "토마토"], "ingredients": ["피클", "양파", "치즈", "케찹", "머스타드"]},
    {"menu": "더블 치즈버거", "category": "버거", "kcal": 479, "protein": 27, "sodium": 896, "allergy": ["우유", "대두", "밀", "쇠고기", "토마토"], "ingredients": ["피클", "양파", "치즈", "케찹", "머스타드"]},
    {"menu": "트리플 치즈버거", "category": "버거", "kcal": 640, "protein": 38, "sodium": 1152, "allergy": ["우유", "대두", "밀", "쇠고기","토마토"], "ingredients": ["피클", "양파", "치즈", "케찹", "머스타드"]},
    {"menu": "햄버거", "category": "버거", "kcal": 266, "protein": 13, "sodium": 450, "allergy": ["대두", "밀", "쇠고기", "토마토"], "ingredients": ["피클", "양파", "케찹", "머스타드"]},
    


    # --- 맥런치 (McLunch) ---
    {"menu": "맥앤치즈 스파이시 치킨 세트 (맥런치)", "category": "버거", "kcal": 631, "protein": 25, "sodium": 1555, "allergy": ["난류", "우유", "대두", "밀", "닭고기", "돼지고기", "토마토"], "ingredients": ["양상추", "토마토", "치폴레마요 소스", "맥앤치즈 소스"]},
    {"menu": "맥앤치즈 더블 비프 세트 (맥런치)", "category": "맥런치", "kcal": 981, "protein": 31, "sodium": 1450, "allergy": ["난류", "우유", "대두", "밀", "닭고기", "돼지고기", "토마토"], "ingredients": ["양파", "양상추", "토마토", "치폴레마요 소스", "맥앤치즈 소스"]},
    {"menu": "빅맥 세트 (맥런치)", "category": "맥런치", "kcal": 930, "protein": 32, "sodium": 1184, "allergy": ["난류", "우유", "대두", "밀", "쇠고기"], "ingredients": ["양파", "피클", "치즈", "양상추", "빅맥 소스"]},
    {"menu": "맥스파이시 상하이버거 세트 (맥런치)", "category": "맥런치", "kcal": 921, "protein": 27, "sodium": 1234, "allergy": ["난류", "대두", "밀", "토마토", "닭고기"], "ingredients": ["양상추", "토마토", "화이트마요 소스"]},
    {"menu": "1955 버거 세트 (맥런치)", "category": "맥런치", "kcal": 965, "protein": 34, "sodium": 1212, "allergy": ["쇠고기", "돼지고기", "난류", "대두", "밀", "우유", "토마토"], "ingredients": ["양파", "베이컨", "양상추", "토마토", "케찹", "스페셜 스모키 소스"]},
    {"menu": "맥크리스피 치킨디럭스 세트 (맥런치)", "category": "맥런치", "kcal": 971, "protein": 28, "sodium": 1561, "allergy": ["쇠고기", "닭고기", "난류", "우유", "대두", "토마토", "밀"], "ingredients": ["양파", "양상추", "토마토", "화이트마요 소스", "스페셜 스모키 소스"]},
    {"menu": "더블 불고기 버거 세트 (맥런치)", "category": "맥런치", "kcal": 959, "protein": 31, "sodium": 1279, "allergy": ["돼지고기", "대두", "밀", "난류", "조개", "굴", "우유"], "ingredients": ["치즈", "양상추", "불고기소스", "화이트마요 소스"]},
    {"menu": "베이컨 토마토 디럭스 세트 (맥런치)", "category": "맥런치", "kcal": 964, "protein": 34, "sodium": 1215, "allergy": ["쇠고기", "돼지고기", "난류", "우유", "대두", "밀", "토마토"], "ingredients": ["양파", "치즈", "베이컨", "양상추", "토마토", "화이트마요 소스", "칠리 소스"]},
    {"menu": "토마토 치즈 버거 세트 (맥런치)", "category": "맥런치", "kcal": 860, "protein": 36, "sodium": 1248, "allergy": ["난류", "토마토","우유", "대두", "밀", "쇠고기"], "ingredients": ["양파", "치즈", "양상추", "토마토", "화이트마요 소스","케찹", "머스타드"]},

    

    # --- 해피 스낵 (Happy Snack) ---
    {"menu": "게살 크림 크로켓 스낵랩", "category": "해피 스낵", "kcal": 285, "protein": 7, "sodium": 640, "allergy": ["난류", "우유", "대두", "밀", "땅콩", "게", "조개", "굴"], "ingredients": []},
    {"menu": "솔티드 카라멜 츄러스3조각", "category": "해피 스낵", "kcal": 260, "protein": 3, "sodium": 365, "allergy": ["쇠고기", "난류", "우유", "대두", "밀"], "ingredients": []},
    {"menu": "그리머스쉐이크", "category": "해피 스낵", "kcal": 366, "protein": 9, "sodium": 180, "allergy": ["우유"], "ingredients": []},
    {"menu": "맥윙2조각", "category": "해피 스낵", "kcal": 228, "protein": 14, "sodium": 602, "allergy": ["난류", "대두", "밀", "닭고기"], "ingredients": []},
    {"menu": "아이스드립커피 M", "category": "해피 스낵", "kcal": 10, "protein": 1, "sodium": 0, "allergy": [], "ingredients": []},
    {"menu": "아이스드립커피 L", "category": "해피 스낵", "kcal": 14, "protein": 1, "sodium": 0, "allergy": [], "ingredients": []},

    

    # --- 사이드&디저트 (Sides & Desserts) ---
    # [사이드 제품군]
    {"menu": "해쉬브라운", "category": "사이드&디저트", "kcal": 162, "protein": 2, "sodium": 345, "allergy": ["대두"], "ingredients": []},
    {"menu": "게살 크림 크로켓 스낵랩", "category": "사이드&디저트", "kcal": 285, "protein": 7, "sodium": 640, "allergy": ["난류", "우유", "대두", "밀", "땅콩", "게", "조개", "굴"], "ingredients": []},
    {"menu": "상하이치킨스낵랩", "category": "사이드&디저트", "kcal": 300, "protein": 11, "sodium": 823, "allergy": ["난류", "대두", "밀", "돼지고기", "닭고기"], "ingredients": []},
    {"menu": "골든모짜렐라치즈스틱2조각", "category": "사이드&디저트", "kcal": 165, "protein": 8, "sodium": 288, "allergy": ["우유", "대두", "밀"], "ingredients": []},
    {"menu": "골든모짜렐라치즈스틱4조각", "category": "사이드&디저트", "kcal": 330, "protein": 16, "sodium": 577, "allergy": ["우유", "대두", "밀"], "ingredients": []},
    {"menu": "맥너겟4조각", "category": "사이드&디저트", "kcal": 163, "protein": 10, "sodium": 369, "allergy": ["대두", "밀", "닭고기"], "ingredients": []},
    {"menu": "맥너겟6조각", "category": "사이드&디저트", "kcal": 244, "protein": 15, "sodium": 553, "allergy": ["대두", "밀", "닭고기"], "ingredients": []},
    {"menu": "맥스파이시 치킨텐더2조각", "category": "사이드&디저트", "kcal": 190, "protein": 14, "sodium": 763, "allergy": ["대두", "밀", "닭고기"], "ingredients": []},
    {"menu": "후렌치후라이 스몰", "category": "사이드&디저트", "kcal": 210, "protein": 4, "sodium": 183, "allergy": ["대두"], "ingredients": []},
    {"menu": "후렌치후라이 미디엄", "category": "사이드&디저트", "kcal": 324, "protein": 5, "sodium": 282, "allergy": ["대두"], "ingredients": []},
    {"menu": "후렌치후라이 라지", "category": "사이드&디저트", "kcal": 377, "protein": 7, "sodium": 348, "allergy": ["대두"], "ingredients": []},
    {"menu": "디핑소스 스위트앤사워", "category": "사이드&디저트", "kcal": 40, "protein": 0, "sodium": 138, "allergy": ["대두", "밀", "아황산류"], "ingredients": []},
    {"menu": "디핑소스 스위트칠리", "category": "사이드&디저트", "kcal": 52, "protein": 0, "sodium": 204, "allergy": ["토마토"], "ingredients": []},
    {"menu": "디핑소스 케이준", "category": "사이드&디저트", "kcal": 79, "protein": 0, "sodium": 124, "allergy": ["난류", "대두", "굴"], "ingredients": []},
    {"menu": "코울슬로", "category": "사이드&디저트", "kcal": 179, "protein": 1, "sodium": 307, "allergy": ["난류", "대두", "조개", "굴"], "ingredients": []},
    {"menu": "맥윙2조각", "category": "사이드&디저트", "kcal": 228, "protein": 14, "sodium": 602, "allergy": ["난류", "대두", "밀", "닭고기"], "ingredients": []},
    {"menu": "맥윙4조각", "category": "사이드&디저트", "kcal": 455, "protein": 28, "sodium": 1204, "allergy": ["난류", "대두", "밀", "닭고기"], "ingredients": []},
    {"menu": "맥윙8조각", "category": "사이드&디저트", "kcal": 910, "protein": 56, "sodium": 2408, "allergy": ["난류", "대두", "밀", "닭고기"], "ingredients": []},
    {"menu": "맥윙 2조각 콤보", "category": "사이드&디저트", "kcal": 228, "protein": 0, "sodium": 0, "allergy": ["난류", "대두", "밀", "닭고기"], "ingredients": []},
    {"menu": "맥윙 4조각 콤보", "category": "사이드&디저트", "kcal": 455, "protein": 0, "sodium": 0, "allergy": ["난류", "대두", "밀", "닭고기"], "ingredients": []},
    
    # [디저트 제품군]
    {"menu": "오레오 맥플러리", "category": "사이드&디저트", "kcal": 334, "protein": 6, "sodium": 179, "allergy": ["우유", "대두", "밀"], "ingredients": []},
    {"menu": "딸기오레오 맥플러리", "category": "사이드&디저트", "kcal": 305, "protein": 5, "sodium": 138, "allergy": ["우유", "대두", "밀"], "ingredients": []},
    {"menu": "초코오레오 맥플러리", "category": "사이드&디저트", "kcal": 390, "protein": 7, "sodium": 218, "allergy": ["우유", "대두", "밀"], "ingredients": []},
    {"menu": "베리스트로베리맥플러리", "category": "사이드&디저트", "kcal": 327, "protein": 5, "sodium": 228, "allergy": ["우유", "대두", "밀"], "ingredients": []},
    {"menu": "스트로베리콘", "category": "사이드&디저트", "kcal": 142, "protein": 3, "sodium": 96, "allergy": ["우유", "밀"], "ingredients": []},
    {"menu": "아이스크림콘", "category": "사이드&디저트", "kcal": 146, "protein": 3, "sodium": 67, "allergy": ["우유", "밀"], "ingredients": []},
    {"menu": "초코선데이아이스크림", "category": "사이드&디저트", "kcal": 323, "protein": 6, "sodium": 170, "allergy": ["우유", "대두"], "ingredients": []},
    {"menu": "딸기선데이아이스크림", "category": "사이드&디저트", "kcal": 271, "protein": 5, "sodium": 96, "allergy": ["우유"], "ingredients": []},
    {"menu": "바닐라선데이아이스크림", "category": "사이드&디저트", "kcal": 201, "protein": 4, "sodium": 83, "allergy": ["우유"], "ingredients": []},
    {"menu": "솔티드 카라멜 츄러스3조각", "category": "사이드&디저트", "kcal": 260, "protein": 3, "sodium": 365, "allergy": ["쇠고기", "난류", "우유", "대두", "밀"], "ingredients": []},
    {"menu": "카라멜 팝콘 맥플러리", "category": "사이드&디저트", "kcal": 361, "protein": 5, "sodium": 278, "allergy": ["우유", "대두"], "ingredients": []},
    {"menu": "스트로베리 카라멜 팝콘 맥플러리", "category": "사이드&디저트", "kcal": 355, "protein": 5, "sodium": 327, "allergy": ["우유", "대두"], "ingredients": []},

    

    # --- 맥모닝 (McMorning) ---
    {"menu": "에그 맥머핀", "category": "맥모닝", "kcal": 306, "protein": 19, "sodium": 712, "allergy": ["난류", "우유", "대두", "밀", "돼지고기"], "ingredients": ["베이컨", "라운드 에그", "치즈"]},
    {"menu": "베이컨 에그 맥머핀", "category": "맥모닝", "kcal": 327, "protein": 19, "sodium": 687, "allergy": ["난류", "우유", "대두", "밀", "돼지고기"], "ingredients": ["베이컨", "라운드 에그", "치즈"]},
    {"menu": "베이컨 토마토 에그 머핀", "category": "맥모닝", "kcal": 341, "protein": 17, "sodium": 666, "allergy": ["난류", "대두", "밀", "돼지고기", "토마토"], "ingredients": ["베이컨", "라운드 에그", "양상추", "토마토", "화이트마요 소스"]},
    {"menu": "소시지 에그 맥머핀", "category": "맥모닝", "kcal": 432, "protein": 23, "sodium": 835, "allergy": ["난류", "우유", "대두", "밀", "돼지고기"], "ingredients": ["라운드 에그", "치즈"]},
    {"menu": "디럭스 브렉퍼스트", "category": "맥모닝", "kcal": 768, "protein": 29, "sodium": 1365, "allergy": ["난류", "우유", "대두", "밀", "돼지고기"], "ingredients": ["라운드 에그", "치즈"]},
    {"menu": "핫케익 2조각", "category": "맥모닝", "kcal": 223, "protein": 6, "sodium": 342, "allergy": ["난류", "우유", "대두", "밀"], "ingredients": []},
    {"menu": "핫케익 3조각", "category": "맥모닝", "kcal": 335, "protein": 9, "sodium": 513, "allergy": ["난류", "우유", "대두", "밀"], "ingredients": []},
    {"menu": "치킨 치즈 머핀", "category": "맥모닝", "kcal": 498, "protein": 23, "sodium": 1277, "allergy": ["난류", "우유", "대두", "밀", "닭고기"], "ingredients": ["치즈", "화이트마요 소스"]},
    {"menu": "베이컨 에그 맥그리들", "category": "맥모닝", "kcal": 400, "protein": 17, "sodium": 1032, "allergy": ["난류", "우유", "대두", "밀", "돼지고기"], "ingredients": ["베이컨", "라운드 에그", "치즈"]},
    {"menu": "소시지 에그 맥그리들", "category": "맥모닝", "kcal": 505, "protein": 22, "sodium": 1181, "allergy": ["난류", "우유", "대두", "밀", "돼지고기"], "ingredients": ["라운드 에그", "치즈"]},
    {"menu": "그릴드 치킨 모닝 버거", "category": "맥모닝", "kcal": 358, "protein": 19, "sodium": 913, "allergy": ["쇠고기", "닭고기", "난류", "우유", "대두", "토마토", "밀"], "ingredients": ["양상추", "토마토", "치즈", "화이트마요 소스", "타르타르 소스"]},
    {"menu": "더블 그릴드 치킨 모닝 버거", "category": "맥모닝", "kcal": 414, "protein": 30, "sodium": 1262, "allergy": ["쇠고기", "닭고기", "난류", "우유", "대두", "토마토", "밀"], "ingredients": ["양상추", "토마토", "치즈", "화이트마요 소스", "타르타르 소스"]},

    

    # --- 해피밀 (Happy Meal) ---
    {"menu": "에그 맥머핀 (해피밀)", "category": "해피밀", "kcal": 306, "protein": 19, "sodium": 712, "allergy": ["난류", "우유", "대두", "밀", "돼지고기"], "ingredients": ["베이컨", "라운드 에그", "치즈"]},
    {"menu": "핫케익 2조각 (해피밀)", "category": "해피밀", "kcal": 223, "protein": 6, "sodium": 342, "allergy": ["난류", "우유", "대두", "밀"], "ingredients": []},
    {"menu": "불고기 버거 (해피밀)", "category": "해피밀", "kcal": 408, "protein": 14, "sodium": 670, "allergy": ["돼지고기", "대두", "밀", "난류", "조개", "굴"], "ingredients": ["양상추", "불고기소스", "화이트마요 소스"]},
    {"menu": "치즈버거 (해피밀)", "category": "해피밀", "kcal": 318, "protein": 16, "sodium": 612, "allergy": ["우유", "대두", "밀", "쇠고기", "토마토"], "ingredients": ["피클", "양파", "치즈", "케찹", "머스타드"]},
    {"menu": "맥너겟 4조각 (해피밀)", "category": "해피밀", "kcal": 163, "protein": 10, "sodium": 369, "allergy": ["대두", "밀", "닭고기"], "ingredients": []},
    {"menu": "해쉬브라운 (해피밀)", "category": "해피밀", "kcal": 162, "protein": 2, "sodium": 345, "allergy": ["대두"], "ingredients": []},
    {"menu": "후룻볼 파인애플 (해피밀)", "category": "해피밀", "kcal": 75, "protein": 1, "sodium": 0, "allergy": [], "ingredients": []},
    {"menu": "후렌치후라이 스몰 (해피밀)", "category": "해피밀", "kcal": 210, "protein": 4, "sodium": 183, "allergy": ["대두"], "ingredients": []},

    

    # --- 맥카페&음료 (McCafe & Drinks) ---
    # [음료 제품군]
    {"menu": "코카콜라 M", "category": "맥카페&음료", "kcal": 133, "protein": 0, "sodium": 9, "allergy": [], "ingredients": []},
    {"menu": "코카콜라 L", "category": "맥카페&음료", "kcal": 185, "protein": 0, "sodium": 13, "allergy": [], "ingredients": []},
    {"menu": "코카콜라제로 M", "category": "맥카페&음료", "kcal": 0, "protein": 0, "sodium": 34, "allergy": [], "ingredients": []},
    {"menu": "코카콜라제로 L", "category": "맥카페&음료", "kcal": 0, "protein": 0, "sodium": 47, "allergy": [], "ingredients": []},
    {"menu": "환타 M", "category": "맥카페&음료", "kcal": 62, "protein": 0, "sodium": 16, "allergy": [], "ingredients": []},
    {"menu": "환타 L", "category": "맥카페&음료", "kcal": 86, "protein": 0, "sodium": 22, "allergy": [], "ingredients": []},
    {"menu": "스프라이트 M", "category": "맥카페&음료", "kcal": 140, "protein": 0, "sodium": 28, "allergy": [], "ingredients": []},
    {"menu": "스프라이트 L", "category": "맥카페&음료", "kcal": 194, "protein": 0, "sodium": 39, "allergy": [], "ingredients": []},
    {"menu": "스프라이트제로 M", "category": "맥카페&음료", "kcal": 0, "protein": 0, "sodium": 16, "allergy": [], "ingredients": []},
    {"menu": "스프라이트제로 L", "category": "맥카페&음료", "kcal": 0, "protein": 0, "sodium": 22, "allergy": [], "ingredients": []},
    {"menu": "딸기쉐이크", "category": "맥카페&음료", "kcal": 367, "protein": 9, "sodium": 180, "allergy": ["우유"], "ingredients": []},
    {"menu": "초코쉐이크", "category": "맥카페&음료", "kcal": 375, "protein": 9, "sodium": 236, "allergy": ["우유", "대두"], "ingredients": []},
    {"menu": "바닐라쉐이크", "category": "맥카페&음료", "kcal": 366, "protein": 9, "sodium": 206, "allergy": ["우유"], "ingredients": []},
    {"menu": "그리머스쉐이크", "category": "맥카페&음료", "kcal": 366, "protein": 9, "sodium": 180, "allergy": ["우유"], "ingredients": []},
    {"menu": "피치아이스티 M", "category": "맥카페&음료", "kcal": 162, "protein": 0, "sodium": 8, "allergy": ["복숭아"], "ingredients": []},
    {"menu": "피치아이스티 L", "category": "맥카페&음료", "kcal": 229, "protein": 1, "sodium": 11, "allergy": ["복숭아"], "ingredients": []},
    {"menu": "망고피치아이스티 M", "category": "맥카페&음료", "kcal": 216, "protein": 0, "sodium": 23, "allergy": ["복숭아"], "ingredients": []},
    {"menu": "망고피치아이스티 L", "category": "맥카페&음료", "kcal": 342, "protein": 1, "sodium": 43, "allergy": ["복숭아"], "ingredients": []},
    {"menu": "오렌지주스캔", "category": "맥카페&음료", "kcal": 56, "protein": 1, "sodium": 47, "allergy": [], "ingredients": []},
    {"menu": "망고 맥피즈 M", "category": "맥카페&음료", "kcal": 165, "protein": 0, "sodium": 36, "allergy": [], "ingredients": []},
    {"menu": "망고 맥피즈 L", "category": "맥카페&음료", "kcal": 271, "protein": 0, "sodium": 61, "allergy": [], "ingredients": []},

    # [맥카페(커피) 제품군]
    {"menu": "카페라떼 M", "category": "맥카페&음료", "kcal": 149, "protein": 8, "sodium": 79, "allergy": ["우유"], "ingredients": []},
    {"menu": "카페라떼 L", "category": "맥카페&음료", "kcal": 194, "protein": 10, "sodium": 105, "allergy": ["우유"], "ingredients": []},
    {"menu": "카푸치노 M", "category": "맥카페&음료", "kcal": 93, "protein": 5, "sodium": 49, "allergy": ["우유"], "ingredients": []},
    {"menu": "카푸치노 L", "category": "맥카페&음료", "kcal": 120, "protein": 7, "sodium": 62, "allergy": ["우유"], "ingredients": []},
    {"menu": "아메리카노 M", "category": "맥카페&음료", "kcal": 12, "protein": 1, "sodium": 0, "allergy": [], "ingredients": []},
    {"menu": "아메리카노 L", "category": "맥카페&음료", "kcal": 15, "protein": 1, "sodium": 0, "allergy": [], "ingredients": []},
    {"menu": "드립커피 M", "category": "맥카페&음료", "kcal": 10, "protein": 1, "sodium": 0, "allergy": [], "ingredients": []},
    {"menu": "드립커피 L", "category": "맥카페&음료", "kcal": 12, "protein": 1, "sodium": 0, "allergy": [], "ingredients": []},
    {"menu": "아이스드립커피 M", "category": "맥카페&음료", "kcal": 10, "protein": 1, "sodium": 0, "allergy": [], "ingredients": []},
    {"menu": "아이스드립커피 L", "category": "맥카페&음료", "kcal": 14, "protein": 1, "sodium": 0, "allergy": [], "ingredients": []},
    {"menu": "아이스아메리카노 M", "category": "맥카페&음료", "kcal": 9, "protein": 1, "sodium": 0, "allergy": [], "ingredients": []},
    {"menu": "아이스아메리카노 L", "category": "맥카페&음료", "kcal": 10, "protein": 0, "sodium": 0, "allergy": [], "ingredients": []},
    {"menu": "아이스카페라떼 M", "category": "맥카페&음료", "kcal": 109, "protein": 6, "sodium": 50, "allergy": ["우유"], "ingredients": []},
    {"menu": "아이스카페라떼 L", "category": "맥카페&음료", "kcal": 134, "protein": 6, "sodium": 63, "allergy": ["우유"], "ingredients": []},
    {"menu": "바닐라라떼 M", "category": "맥카페&음료", "kcal": 227, "protein": 8, "sodium": 79, "allergy": ["우유"], "ingredients": []},
    {"menu": "바닐라라떼 L", "category": "맥카페&음료", "kcal": 323, "protein": 10, "sodium": 105, "allergy": ["우유"], "ingredients": []},
    {"menu": "아이스바닐라라떼 M", "category": "맥카페&음료", "kcal": 186, "protein": 6, "sodium": 50, "allergy": ["우유"], "ingredients": []},
    {"menu": "아이스바닐라라떼 L", "category": "맥카페&음료", "kcal": 263, "protein": 6, "sodium": 63, "allergy": ["우유"], "ingredients": []},
    
    # [디카페인 커피 제품군]
    {"menu": "디카페인아메리카노 M", "category": "맥카페&음료", "kcal": 12, "protein": 1, "sodium": 0, "allergy": [], "ingredients": []},
    {"menu": "디카페인아메리카노 L", "category": "맥카페&음료", "kcal": 12, "protein": 1, "sodium": 4, "allergy": [], "ingredients": []},
    {"menu": "디카페인아이스아메리카노 M", "category": "맥카페&음료", "kcal": 8, "protein": 1, "sodium": 0, "allergy": [], "ingredients": []},
    {"menu": "디카페인아이스아메리카노 L", "category": "맥카페&음료", "kcal": 10, "protein": 1, "sodium": 0, "allergy": [], "ingredients": []},
    {"menu": "디카페인카페라떼 M", "category": "맥카페&음료", "kcal": 150, "protein": 8, "sodium": 85, "allergy": ["우유"], "ingredients": []},
    {"menu": "디카페인카페라떼 L", "category": "맥카페&음료", "kcal": 190, "protein": 10, "sodium": 107, "allergy": ["우유"], "ingredients": []},
    {"menu": "디카페인아이스카페라떼 M", "category": "맥카페&음료", "kcal": 114, "protein": 6, "sodium": 54, "allergy": ["우유"], "ingredients": []},
    {"menu": "디카페인아이스카페라떼 L", "category": "맥카페&음료", "kcal": 133, "protein": 7, "sodium": 65, "allergy": ["우유"], "ingredients": []},
    {"menu": "디카페인카푸치노 M", "category": "맥카페&음료", "kcal": 89, "protein": 5, "sodium": 49, "allergy": ["우유"], "ingredients": []},
    {"menu": "디카페인카푸치노 L", "category": "맥카페&음료", "kcal": 120, "protein": 6, "sodium": 65, "allergy": ["우유"], "ingredients": []},
    {"menu": "디카페인바닐라라떼 M", "category": "맥카페&음료", "kcal": 227, "protein": 8, "sodium": 85, "allergy": ["우유"], "ingredients": []},
    {"menu": "디카페인바닐라라떼 L", "category": "맥카페&음료", "kcal": 319, "protein": 10, "sodium": 107, "allergy": ["우유"], "ingredients": []},
    {"menu": "디카페인아이스바닐라라떼 M", "category": "맥카페&음료", "kcal": 191, "protein": 6, "sodium": 54, "allergy": ["우유"], "ingredients": []},
    {"menu": "디카페인아이스바닐라라떼 L", "category": "맥카페&음료", "kcal": 263, "protein": 7, "sodium": 65, "allergy": ["우유"], "ingredients": []},

]

df = pd.DataFrame(menu_data)

# ==========================================
# 2. 통계 기반 성별/연령별 영양 기준표 정의
# ==========================================
MALE_NUTRITION_STANDARDS = {
    "유아 (1-5세)": {"kcal": 1400, "protein": 25, "sodium": 1000},
    "아동 (6-11세)": {"kcal": 2000, "protein": 50, "sodium": 1400},
    "청소년 (12-18세)": {"kcal": 2600, "protein": 65, "sodium": 1500},
    "청년 (19-29세)": {"kcal": 2500, "protein": 65, "sodium": 1500},
    "중년 (30-49세)": {"kcal": 2400, "protein": 65, "sodium": 1500},
    "장년 (50-64세)": {"kcal": 2200, "protein": 65, "sodium": 1500},
    "노년 (65세 이상)": {"kcal": 2000, "protein": 60, "sodium": 1200}
}

FEMALE_NUTRITION_STANDARDS = {
    "유아 (1-5세)": {"kcal": 1400, "protein": 20, "sodium": 1000},
    "아동 (6-11세)": {"kcal": 1800, "protein": 40, "sodium": 1300},
    "청소년 (12-18세)": {"kcal": 2000, "protein": 55, "sodium": 1500},
    "청년 (19-29세)": {"kcal": 2000, "protein": 55, "sodium": 1500},
    "중년 (30-49세)": {"kcal": 1900, "protein": 50, "sodium": 1500},
    "장년 (50-64세)": {"kcal": 1700, "protein": 50, "sodium": 1500},
    "노년 (65세 이상)": {"kcal": 1600, "protein": 45, "sodium": 1100}
}

def get_age_group(age):
    if age <= 5: return "유아 (1-5세)"
    elif age <= 11: return "아동 (6-11세)"
    elif age <= 18: return "청소년 (12-18세)"
    elif age <= 29: return "청년 (19-29세)"
    elif age <= 49: return "중년 (30-49세)"
    elif age <= 64: return "장년 (50-64세)"
    else: return "노년 (65세 이상)"

# --- 영구 데이터 보존 처리 (JSON 기반 데이터베이스) ---
DB_FILE = "mcd_users_storage.json"

def load_persistent_users():
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            pass
    return {"admin": {"pw": "admin", "name": "관리자"}}

def save_persistent_user(user_id, pw, name):
    current_db = load_persistent_users()
    current_db[user_id] = {"pw": pw, "name": name}
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(current_db, f, ensure_ascii=False, indent=4)

def delete_persistent_user(user_id):
    current_db = load_persistent_users()
    if user_id in current_db:
        del current_db[user_id]
        with open(DB_FILE, "w", encoding="utf-8") as f:
            json.dump(current_db, f, ensure_ascii=False, indent=4)

# 세션 상태 초기화
if "tab1_category" not in st.session_state:
    st.session_state.tab1_category = "버거"
if "tab2_category" not in st.session_state:
    st.session_state.tab2_category = "버거"
if 'cart' not in st.session_state:
    st.session_state['cart'] = []
if 'compare_category' not in st.session_state:
    st.session_state.compare_category = "버거"
if 'user_id' not in st.session_state:
    st.session_state.user_id = None
if 'user_name' not in st.session_state:
    st.session_state.user_name = None
if "login_sub_mode" not in st.session_state:
    st.session_state.login_sub_mode = "로그인"

def on_login_mode_change():
    st.session_state.login_sub_mode = st.session_state.login_mode_radio

# --- 3. 로그인 / 인증 모듈 ---
if st.session_state.user_name is None:
    _, login_col, _ = st.columns([1, 1.2, 1])
    with login_col:
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown("<h2 style='text-align: center; color: #FFBC0D;'>🍔</h2>", unsafe_allow_html=True)
        users_database = load_persistent_users()
        
        if st.session_state.login_sub_mode == "로그인":
            st.write("### 로그인")
            login_id = st.text_input("아이디(ID)", placeholder="아이디를 입력하세요")
            login_pw = st.text_input("비밀번호(PW)", type="password", placeholder="비밀번호를 입력하세요")
            if st.button("로그인하기", type="primary", use_container_width=True):
                if login_id in users_database and users_database[login_id]["pw"] == login_pw:
                    st.session_state.user_id = login_id
                    st.session_state.user_name = users_database[login_id]["name"]
                    st.toast(f" {st.session_state.user_name}님, 환영합니다!")
                    st.rerun()
                else:
                    st.error(" 아이디 또는 비밀번호가 틀렸거나 존재하지 않는 계정입니다.")
                    
        elif st.session_state.login_sub_mode == "회원가입":
            st.write("### 회원가입")
            reg_id = st.text_input("새 아이디 만들기", placeholder="사용할 ID 입력")
            reg_pw = st.text_input("새 비밀번호 설정", type="password", placeholder="사용할 비밀번호 입력")
            reg_name = st.text_input("사용자 이름(닉네임)", placeholder="예: 홍길동")
            if st.button("가입하기", type="primary", use_container_width=True):
                if not reg_id.strip() or not reg_pw.strip() or not reg_name.strip():
                    st.error("빈칸 없이 모든 항목을 입력해 주세요.")
                elif reg_id in users_database:
                    st.error("이미 존재하는 아이디입니다. 다른 아이디를 사용해 주세요.")
                else:
                    save_persistent_user(reg_id.strip(), reg_pw.strip(), reg_name.strip())
                    st.toast("회원가입 성공! 로그인 화면으로 이동합니다.")
                    st.session_state.login_sub_mode = "로그인"
                    st.rerun()

        elif st.session_state.login_sub_mode == "비밀번호 변경":
            st.write("### 비밀번호 변경")
            find_id = st.text_input("아이디(ID)", placeholder="비밀번호를 변경할 계정 ID 입력")
            current_pw = st.text_input("현재 비밀번호", type="password", placeholder="현재 비밀번호 입력")
            new_pw = st.text_input("새 비밀번호 설정", type="password", placeholder="새로운 비밀번호 입력")
            confirm_pw = st.text_input("새 비밀번호 확인", type="password", placeholder="새로운 비밀번호 재입력")
            if st.button("비밀번호 변경하기", type="primary", use_container_width=True):
                if not find_id.strip() or not current_pw.strip() or not new_pw.strip() or not confirm_pw.strip():
                    st.error("빈칸 없이 모든 항목을 입력해 주세요.")
                elif find_id not in users_database or users_database[find_id]["pw"] != current_pw:
                    st.error("아이디가 존재하지 않거나 현재 비밀번호가 일치하지 않습니다.")
                elif new_pw != confirm_pw:
                    st.error("새 비밀번호와 새 비밀번호 확인이 일치하지 않습니다.")
                elif current_pw == new_pw:
                    st.error("새 비밀번호는 현재 비밀번호와 다르게 설정해야 합니다.")
                else:
                    user_nickname = users_database[find_id]["name"]
                    save_persistent_user(find_id.strip(), new_pw.strip(), user_nickname)
                    st.toast("비밀번호 변경 완료! 로그인 화면으로 이동합니다.")
                    st.session_state.login_sub_mode = "로그인"
                    st.rerun()
        
        st.markdown("<br><hr>", unsafe_allow_html=True)
        st.radio(
            "접속 형태 전환", 
            ["로그인", "회원가입", "비밀번호 변경"], 
            index=["로그인", "회원가입", "비밀번호 변경"].index(st.session_state.login_sub_mode), 
            horizontal=True,
            key="login_mode_radio",
            on_change=on_login_mode_change
        )
    st.stop()

# --- 4. 콜백 함수 구조 정의 ---
def add_to_cart(item_name):
    st.session_state['cart'].append(item_name)
    st.toast(f" {item_name}가 장바구니에 추가되었습니다!")

def remove_one_from_cart(item_name):
    if item_name in st.session_state['cart']:
        st.session_state['cart'].remove(item_name)
        st.toast(f" {item_name} 제품의 수량을 1개 뺐습니다.")

def update_item_count_direct(item_name, target_count):
    st.session_state['cart'] = [i for i in st.session_state['cart'] if i != item_name]
    if target_count > 0:
        for _ in range(target_count):
            st.session_state['cart'].append(item_name)

def clear_cart():
    st.session_state['cart'] = []
    st.toast("장바구니를 비웠습니다.")

def logout_user():
    st.session_state.user_id = None
    st.session_state.user_name = None
    st.toast("로그아웃 되었습니다.")

def deregister_user():
    if st.session_state.user_id:
        delete_persistent_user(st.session_state.user_id)
        st.session_state.user_id = None
        st.session_state.user_name = None
        st.toast("회원탈퇴가 완료되었습니다. 이용해 주셔서 감사합니다.")

def change_tab1_category(cat_name):
    st.session_state.tab1_category = cat_name

def change_tab2_category(cat_name):
    st.session_state.tab2_category = cat_name

def change_compare_category(cat_name):
    st.session_state.compare_category = cat_name

# --- 5. 사이드바 컨트롤 패널 ---
st.sidebar.header("👤 사용자 맞춤 설정")
user_gender = st.sidebar.radio("성별", ["남성", "여성"], horizontal=True)
user_age = st.sidebar.number_input("나이", min_value=0, max_value=120, value=25, step=1)

goal_options = ["저칼로리", "저지방", "저염", "고단백", "고칼로리"]
user_goals = st.sidebar.multiselect("식단 목표 (다중 선택 가능)", goal_options, default=[])

allergy_options = ["난류", "우유", "대두", "밀", "쇠고기", "닭고기", "돼지고기", "토마토", "조개", "굴", "새우", "아황산류", "게", "땅콩", "복숭아"]
user_allergies = st.sidebar.multiselect("보유 알레르기 성분 (다중 선택 가능)", allergy_options)

dislike_options = ["피클", "양파", "치즈", "베이컨", "양상추", "토마토", "라운드 에그","불고기소스", "칠리 소스", "케찹", "머스타드", "화이트마요 소스", "스파이시 어니언 소스", "빅맥 소스", "스페셜 스모키 소스", "타르타르 소스", "치폴레마요 소스", "맥앤치즈 소스"]
user_dislikes = st.sidebar.multiselect("기피 식재료 및 소스", dislike_options)

st.sidebar.markdown("---")
st.sidebar.header("실시간 나의 장바구니")

if st.session_state['cart']:
    cart_counts = pd.Series(st.session_state['cart']).value_counts()
    for item, count in cart_counts.items():
        cart_col_txt, cart_col_btn = st.sidebar.columns([4, 1])
        cart_col_txt.text(f"• {item} {count}개")
        with cart_col_btn:
            st.markdown('<div class="clear-link-btn">', unsafe_allow_html=True)
            st.button("X", key=f"side_del_{item}", on_click=remove_one_from_cart, args=(item,))
            st.markdown('</div>', unsafe_allow_html=True)
            
    st.sidebar.markdown("<br>", unsafe_allow_html=True)
    if st.sidebar.button("장바구니 전체 비우기", key="clear_cart_actual_btn", use_container_width=True):
        clear_cart()
        st.rerun()
else:
    st.sidebar.info("장바구니가 비어 있습니다.")

st.sidebar.markdown("<br><br><br><hr>", unsafe_allow_html=True)
st.markdown('<div class="clear-link-btn">', unsafe_allow_html=True)
st.sidebar.button("로그아웃", key="sidebar_logout_btn", on_click=logout_user)
st.sidebar.button("회원탈퇴", key="sidebar_deregister_btn", on_click=deregister_user)
st.markdown('</div>', unsafe_allow_html=True)

# --- 6. 메인 대시보드 시스템 본문 ---
st.title("🍔 McDonald's 영양 분석")
st.markdown(f"**🙋‍♂️ {st.session_state.user_name}** 님 환영합니다!")
st.markdown("---")

tab1, tab2, tab3, tab4 = st.tabs(["메뉴 영양/알레르기", "맞춤형 추천", "메뉴 비교", "내 장바구니"])

# --- TAB 1: 메뉴 별 영양 및 필터 정보 스크리닝 ---
with tab1:
    categories = ["버거", "맥런치", "해피 스낵", "맥모닝", "사이드&디저트", "해피밀" , "맥카페&음료"]
    cat_cols = st.columns(len(categories))

    for i, cat in enumerate(categories):
        is_active = (st.session_state.tab1_category == cat)
        cat_cols[i].button(cat, key=f"btn_tab1_{cat}", type="primary" if is_active else "secondary", use_container_width=True, on_click=change_tab1_category, args=(cat,))

    current_cat = st.session_state.tab1_category
    filtered_df = df[df['category'] == current_cat]
    st.markdown(f"### {current_cat} 전체 메뉴")
    
    if filtered_df.empty:
        st.info(f"현재 {current_cat} 카테고리에 준비된 메뉴 데이터가 없습니다.")
    else:
        rows = [filtered_df.iloc[i:i+3] for i in range(0, len(filtered_df), 3)]
        for row in rows:
            cols = st.columns(3)
            for idx, (_, info) in enumerate(row.iterrows()):
                with cols[idx].container(border=True):
                    st.markdown(f"<div class='menu-card-title'>{info['menu']}</div>", unsafe_allow_html=True)
                    st.caption(f"🔥 {info['kcal']} kcal | 💪 {info['protein']}g | 🧂 {info['sodium']}mg")
                    
                    danger_allergies = [a for a in info['allergy'] if a in user_allergies]
                    danger_dislikes = [d for d in info['ingredients'] if d in user_dislikes]
                    
                    if danger_allergies:
                        st.error(f"⚠️ 알레르기: {', '.join(danger_allergies)}")
                    elif danger_dislikes:
                        st.warning(f"❌ 기피재료: {', '.join(danger_dislikes)}")
                    else:
                        st.success("✅ 안심 메뉴")
                        
                    st.button("담기", key=f"add_{info['menu']}", on_click=add_to_cart, args=(info['menu'],), use_container_width=True)

# --- TAB 2: 맞춤형 AI 추천 ---
with tab2:
    safe_df = df[~df['allergy'].apply(lambda x: any(item in x for item in user_allergies))].copy()
    safe_df = safe_df[~safe_df['ingredients'].apply(lambda x: any(item in x for item in user_dislikes))]
    
    if safe_df.empty:
        st.warning("조건에 충족하는 안전 추천 제품군이 비어 있습니다.")
    else:
        rec_categories = ["버거", "맥런치", "해피 스낵", "맥모닝", "사이드&디저트", "해피밀" , "맥카페&음료"]
        cat_cols_t2 = st.columns(len(rec_categories))
        for i, cat in enumerate(rec_categories):
            is_active_t2 = (st.session_state.tab2_category == cat)
            cat_cols_t2[i].button(cat, key=f"btn_tab2_{cat}", type="primary" if is_active_t2 else "secondary", use_container_width=True, on_click=change_tab2_category, args=(cat,))
                
        current_rec_cat = st.session_state.tab2_category
        cat_mask = safe_df['category'] == current_rec_cat
        cat_data = safe_df[cat_mask].copy()
        
        if cat_data.empty:
            st.info(f"지정된 제외 성분으로 인해 현재 {current_rec_cat}군에 매칭되는 제품이 없습니다.")
        else:
            cat_data['score'] = 0.0
            diff_kcal = cat_data['kcal'].max() - cat_data['kcal'].min()
            diff_prot = cat_data['protein'].max() - cat_data['protein'].min()
            diff_sod = cat_data['sodium'].max() - cat_data['sodium'].min()
            
            if user_goals:
                for goal in user_goals:
                    if goal in ["저칼로리", "저지방"]:
                        cat_data['score'] += (cat_data['kcal'].max() - cat_data['kcal']) / diff_kcal if diff_kcal > 0 else 0.0
                    elif goal == "고칼로리":
                        cat_data['score'] += (cat_data['kcal'] - cat_data['kcal'].min()) / diff_kcal if diff_kcal > 0 else 0.0
                    elif goal == "고단백":
                        cat_data['score'] += (cat_data['protein'] - cat_data['protein'].min()) / diff_prot if diff_prot > 0 else 0.0
                    elif goal == "저염":
                        cat_data['score'] += (cat_data['sodium'].max() - cat_data['sodium']) / diff_sod if diff_sod > 0 else 0.0
            
            cat_rec_df = cat_data.sort_values(by="score", ascending=False).head(3)
            
            st.markdown(f"### {current_rec_cat} 추천 TOP {len(cat_rec_df)}")
            rec_cols = st.columns(3)
            for idx, (_, info) in enumerate(cat_rec_df.reset_index(drop=True).iterrows()):
                with rec_cols[idx].container(border=True):
                    st.markdown(f"<div class='menu-card-title'>TOP {idx+1} : {info['menu']}</div>", unsafe_allow_html=True)
                    st.caption(f"🔥 {info['kcal']} kcal | 💪 {info['protein']}g | 🧂 {info['sodium']}mg")
                    st.success("목표 기준 부합 안심메뉴")
                    st.button("메뉴 담기", key=f"rec_add_{info['menu']}", on_click=add_to_cart, args=(info['menu'],), use_container_width=True)

# --- TAB 3: 메뉴 비교 리포트 모듈 (요청하신 카테고리 한정 노출 기능 구현 완료) ---
with tab3:
    st.markdown("### 메뉴 비교 분석")
    
    compare_categories = ["버거", "맥런치", "해피 스낵", "맥모닝", "사이드&디저트", "해피밀", "맥카페&음료"]
    filter_cols = st.columns(len(compare_categories))
    for i, cat in enumerate(compare_categories):
        is_comp_active = (st.session_state.compare_category == cat)
        filter_cols[i].button(
            f"{cat}", 
            key=f"btn_tab3_filter_{cat}", 
            type="primary" if is_comp_active else "secondary", 
            use_container_width=True, 
            on_click=change_compare_category, 
            args=(cat,)
        )
            
    # 현재 선택된 카테고리에 속한 메뉴만 확보
    target_cat = st.session_state.compare_category
    sorted_menus_target = df[df['category'] == target_cat]['menu'].tolist()
    
    # [교차 선택 무결성 조치] 다른 카테고리로 넘어가도 이미 멀티셀렉트에 선택된 값은 옵션에서 누락되지 않아야 풀림 에러가 안 납니다.
    current_selections = st.session_state.get('tab3_pure_menu_key', [])
    
    # 현재 선택된 메뉴 + 지정 카테고리의 순수 메뉴만 노출 (대괄호 [] 완벽 제거 상태)
    total_selectable_menus = list(dict.fromkeys(current_selections + sorted_menus_target))
    
    compare_menus = st.multiselect(
        "비교 분석을 원하는 제품 2가지를 골라주세요 (복합 교차 가능)", 
        total_selectable_menus,
        key='tab3_pure_menu_key',
        max_selections=2
    )
    
    if len(compare_menus) == 2:
        compare_df = df[df['menu'].isin(compare_menus)].drop_duplicates(subset=['menu'])
        if len(compare_df) < 2:
            st.warning("서로 고유한 제품 목록을 지정해 주세요.")
        else:
            view_df = compare_df[['menu', 'category', 'kcal', 'protein', 'sodium']].set_index('menu')
            st.dataframe(view_df, use_container_width=True)
            
            st.markdown("#### 대조 그래프")
            g_col1, g_col2, g_col3 = st.columns(3)
            with g_col1:
                st.caption("열량 대조 (kcal)")
                st.bar_chart(compare_df.set_index('menu')[['kcal']], horizontal=True, height=200)
            with g_col2:
                st.caption("단백질 대조 (g)")
                st.bar_chart(compare_df.set_index('menu')[['protein']], horizontal=True, height=200)
            with g_col3:
                st.caption("나트륨 대조 (mg)")
                st.bar_chart(compare_df.set_index('menu')[['sodium']], horizontal=True, height=200)
                
            v1, v2 = compare_df.iloc[0], compare_df.iloc[1]
            st.markdown("### 종합 가이드")
            
            guide_cols = st.columns(2)
            with guide_cols[0]:
                if v1['kcal'] != v2['kcal']:
                    lighter, heavier = (v1, v2) if v1['kcal'] < v2['kcal'] else (v2, v1)
                    st.info(f"**🏃 체중 및 칼로리 케어:** 상대적으로 가벼운 식사를 원하신다면 **{lighter['menu']}** ({lighter['category']}) 제품을 권장합니다. (대조군 대비 **{abs(int(v1['kcal'] - v2['kcal']))} kcal** 세이브)")
                else:
                    st.info(f"**🏃 체중 및 칼로리 케어:** 두 제품의 열량이 동일합니다.")
                    
            with guide_cols[1]:
                if v1['protein'] != v2['protein']:
                    higher_protein = v1 if v1['protein'] > v2['protein'] else v2
                    st.success(f"**💪 고단백 집중 가이드:** 더 효율적인 단백질 공급이 필요할 때는 **{higher_protein['menu']}** ({higher_protein['category']}) 선택이 한층 유리합니다.")
                else:
                    st.success("**💪 고단백 집중 가이드:** 두 제품의 단백질 함유량이 동일합니다.")

# --- TAB 4: 내 장바구니 실시간 다차원 분석 ---
with tab4:
    if not st.session_state['cart']:
        st.info("장바구니가 비어 있습니다.")
    else:
        cart_series = pd.Series(st.session_state['cart']).value_counts()
        unique_items = list(cart_series.index)
        cart_rows = [unique_items[i:i+3] for i in range(0, len(unique_items), 3)]
        
        for row in cart_rows:
            cols = st.columns(3)
            for idx, m_name in enumerate(row):
                info = df[df['menu'] == m_name].iloc[0]
                count = cart_series[m_name]
                with cols[idx].container(border=True):
                    st.markdown(f"<div class='menu-card-title'>🛒 {info['menu']}</div>", unsafe_allow_html=True)
                    st.caption(f"구분: {info['category']}")
                    st.markdown(f"🔥 **{info['kcal'] * count}** kcal | 💪 **{info['protein'] * count}**g | 🧂 **{info['sodium'] * count}**mg")
                    
                    st.markdown('<div class="qty-controller-box-fixed">', unsafe_allow_html=True)
                    btn_col_minus, btn_col_txt, btn_col_plus = st.columns([1, 2, 1])
                    
                    with btn_col_minus:
                        st.markdown('<div class="qty-link-btn">', unsafe_allow_html=True)
                        st.button("－", key=f"fixed_minus_{m_name}", on_click=update_item_count_direct, args=(m_name, count - 1))
                        st.markdown('</div>', unsafe_allow_html=True)
                        
                    with btn_col_txt:
                        st.markdown(f'<div style="text-align:center; padding-top:4px;" class="qty-text-display-fixed">{count}개</div>', unsafe_allow_html=True)
                        
                    with btn_col_plus:
                        st.markdown('<div class="qty-link-btn">', unsafe_allow_html=True)
                        st.button("＋", key=f"fixed_plus_{m_name}", on_click=update_item_count_direct, args=(m_name, count + 1))
                        st.markdown('</div>', unsafe_allow_html=True)
                        
                    st.markdown('</div>', unsafe_allow_html=True)
        
        cart_items_all = [df[df['menu'] == m_name].iloc[0] for m_name in st.session_state['cart'] if not df[df['menu'] == m_name].empty]
        cart_df = pd.DataFrame(cart_items_all).reset_index(drop=True)
        total_kcal, total_protein, total_sodium = cart_df['kcal'].sum(), cart_df['protein'].sum(), cart_df['sodium'].sum()
        
        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns(3)
        col1.metric("총 칼로리", f"{total_kcal} kcal")
        col2.metric("총 단백질", f"{total_protein} g")
        col3.metric("총 나트륨", f"{total_sodium} mg")

        # ==========================================
        # [연동 모듈] 파일 통계 기반 남성/여성 표준치 분석 엔진
        # ==========================================
        age_group = get_age_group(user_age)
        
        if user_gender == "남성":
            std = MALE_NUTRITION_STANDARDS[age_group]
            icon = "👨‍⚕️"
        else:
            std = FEMALE_NUTRITION_STANDARDS[age_group]
            icon = "👩‍⚕️"
            
        meal_ratio = 1 / 3
        target_kcal = int(std["kcal"] * meal_ratio)
        target_protein = int(std["protein"] * meal_ratio)
        target_sodium = int(std["sodium"] * meal_ratio)
        
        st.markdown(f"### {icon} 한 끼 평균 대비 분석")
        st.caption(f"본 분석 리포트는 업로드해주신 국민건강영양조사 연령층별 영양소 섭취 통계 데이터 표준 가이드라인에 기반하여 출력됩니다.")
        
        p_kcal = (total_kcal / target_kcal) * 100 if target_kcal > 0 else 0
        p_prot = (total_protein / target_protein) * 100 if target_protein > 0 else 0
        p_sod = (total_sodium / target_sodium) * 100 if target_sodium > 0 else 0
        
        m_col1, m_col2, m_col3 = st.columns(3)
        with m_col1:
            st.metric(
                label="한 끼 권장 열량 대비 비중", 
                value=f"{int(p_kcal)}%", 
                delta=f"{total_kcal - target_kcal} kcal" if total_kcal != target_kcal else "적정"
            )
        with m_col2:
            st.metric(
                label="한 끼 권장 단백질 대비 비중", 
                value=f"{int(p_prot)}%", 
                delta=f"{total_protein - target_protein} g" if total_protein != target_protein else "적정"
            )
        with m_col3:
            st.metric(
                label="한 끼 권장 나트륨 대비 비중", 
                value=f"{int(p_sod)}%", 
                delta=f"{total_sodium - target_sodium} mg" if total_sodium != target_sodium else "적정",
                delta_color="inverse"
            )
        
        st.markdown("#### 영양 피드백")
        comment_box = []
        
        if p_kcal > 130:
            comment_box.append(f"• **에너지 과다:** 장바구니 총 열량이 {age_group} {user_gender}의 표준 한 끼 비중({target_kcal} kcal)을 크게 초과했습니다. 고칼로리 벌크업 목적이 아니라면 사이드 구성을 조정하시는 것을 권장합니다.")
        elif p_kcal < 70:
            comment_box.append(f"• **에너지 공급 부족:** {user_gender}의 활동량 대비 에너지가 다소 낮습니다. 조금 더 든든한 메인 제품이나 우유 종류를 고려해 보세요.")
            
        if p_prot < 90:
            comment_box.append(f"• **근육 및 단백질 보완 필요:** {age_group} {user_gender} 기준 한 끼 필수 단백질 권장량({target_protein}g)보다 부족합니다. 치킨텐더 추가나 고단백 단품 구성을 고려해 보세요.")
        else:
            comment_box.append(f"• **단백질 충족:** 한 끼에 필요한 단백질({target_protein}g)을 안정적으로 충족하고 있어 근성장 및 대사에 매우 유리합니다.")
            
        if p_sod > 140:
            # 장바구니에 담긴 메뉴명 중 '세트'라는 단어가 포함되어 있는지 실시간 검사
            has_set_menu = any("세트" in m_name for m_name in st.session_state['cart'])
            
            if has_set_menu:
                comment_box.append(f"• **나트륨 섭취 주의:** 표준 한 끼 기준치 대비 나트륨 비중이 지나치게 높습니다. 감자튀김의 소금을 빼고 주문하시거나, 음료를 제로 또는 생수로 전환하여 나트륨 밸런스를 조절해 주세요.")
            else:
                comment_box.append(f"• **나트륨 섭취 주의:** 표준 한 끼 기준치 대비 나트륨 비중이 지나치게 높습니다. 주문 시 버거 내부의 소스를 '적게' 요청해 보세요.")
            
        if len(comment_box) <= 1:
            st.success(f"🎉 현재 세팅은 {age_group} {user_gender} 기준 활동과 신체 대사에 최적화된 고효율 식단 조합입니다.")
        else:
            for comment in comment_box:
                st.write(comment)
        st.markdown("---")

        # ==========================================
        # 최종 알레르기/식단 목적 경고 체크리스트
        # ==========================================
        all_cart_allergies = set([allergy for allergies in cart_df['allergy'] for allergy in allergies])
        final_danger_allergies = [a for a in all_cart_allergies if a in user_allergies]
        all_cart_ingredients = set([ing for ingredients in cart_df['ingredients'] for ing in ingredients])
        final_danger_dislikes = [d for d in all_cart_ingredients if d in user_dislikes]
        
        st.markdown("### 알레르기 및 기피 식재료 검증 결과")
        if final_danger_allergies:
            st.error(f"❌ **알레르기 차단 경고:** 현재 조합에 제한 성분인 **[{', '.join(final_danger_allergies)}]**이 포함되어 주문이 불가능합니다!")
        else:
            st.success("✅ **알레르기 안전성 검증 통과**")
            
        if final_danger_dislikes:
            st.warning(f"⚠️ **기피 식재료 감지:** 장바구니 내 메뉴 중 기피 대상인 **[{', '.join(final_danger_dislikes)}]**을 사용하는 음식을 발견했습니다.")
        
        user_goals_set = set(user_goals)
        if total_sodium > 1100 and "저염" in user_goals_set:
            st.warning("⚠️ **저염 목적 경고:** 현재 조합은 나트륨 스코어가 매우 높습니다. 조절이 필요합니다.")
        elif total_sodium > 1500:
            st.warning("⚠️ **고나트륨 경고:** 일반 기준치 하루 영양 한 끼 나트륨을 초과했습니다.")
        if "저칼로리" in user_goals_set and total_kcal > 600:
            st.warning("🏃 **저칼로리 목적 경고:** 총 열량이 600kcal를 초과했습니다. 제로 음료 선택 및 사이드 변경을 권장합니다.")
        elif "고칼로리" in user_goals_set and total_kcal < 500:
            st.info("💡 **고칼로리 벌크업 팁:** 총 에너지가 부족합니다. 패티 추가 혹은 사이드 업그레이드를 추천합니다.")
        if "고단백" in user_goals_set and total_protein < 35:
            st.info("💡 **고단백 팁:** 단백질 공급량이 목표치(35g) 미만입니다. 고단백 버거 혹은 스낵랩류 추가를 고려해 보세요.")