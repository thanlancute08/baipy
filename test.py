job_roles = [
    {'role': 'Data Analyst', 'skills': ['Python', 'SQL', 'Excel']},
    {'role': 'Data Scientist', 'skills': ['Python', 'R', 'Machine Learning', 'Deep Learning']},
    {'role': 'Machine Learning Engineer', 'skills': ['Python', 'TensorFlow', 'PyTorch', 'Scikit-Learn']},
    {'role': 'Data Engineer', 'skills': ['Python', 'Apache Spark', 'Hadoop', 'SQL']},
    {'role': 'Business Intelligence Analyst', 'skills': ['Python', 'SQL', 'Tableau', 'Power BI', 'Excel']},
    {'role': 'Quantitative Analyst', 'skills': ['R', 'Python', 'MATLAB', 'Statistics']},
    {'role': 'Operations Analyst', 'skills': ['Python', 'SQL', 'Data Visualization', 'Process Improvement']},
    {'role': 'Database Administrator', 'skills': ['SQL', 'Oracle', 'MySQL', 'Database Management']},
    {'role': 'AI Engineer', 'skills': ['Python', 'TensorFlow', 'PyTorch', 'Computer Vision']},
    {'role': 'Statistician', 'skills': ['R', 'SAS', 'Python', 'Statistical Modeling']}
]

my_skills = ['Python', 'SQL', 'Excel']

qualified_roles = []

for job in job_roles:
    qualified = True

    for skill in job['skills']:
        if skill not in my_skills:
            qualified = False
            break

    if qualified:
        qualified_roles.append(job['role'])

print(qualified_roles)


#  bai 1
# print("Cac so nguyen to nho hon 100 la:")
# for num in range(2, 100):
#     is_prime = True
#     for i in range(2, int(num**0.5) + 1):
#         if num % i == 0:
#             is_prime = False
#             break
#     if is_prime:
#         print(num, end=' ')




# bai 2
# print("Chon cach doi nhiet do:")
# print("1.: Chuyen doi tu do C sang do F")
# print("2.: Chuyen doi tu do F sang do C")
# lua_chon = input("Nhap lua chon cua ban (1 hoac 2): ")

# if lua_chon == "1":
#     do_C = float(input("Nhap nhiet do C: "))
#     do_F = (do_C * 9/5) + 32
#     print(f"{do_C} do C = {do_F} do F")
# elif lua_chon == "2":
#     do_F = float(input("Nhap nhiet do F: "))
#     do_C = (do_F - 32) * 5/9
#     print(f"{do_F} do F = {do_C} do C")
# else:
#     print("Lua chon khong hop le. Vui long chon 1 hoac 2.")


# bai 3
# nam_hien_tai = 2026
# ngay_sinh = int(input("Nhap ngay sinh cua ban: "))
# thang_sinh = int(input("Nhap thang sinh cua ban: "))
# nam_sinh = int(input("Nhap nam sinh cua ban: "))

# tuoi = nam_hien_tai - nam_sinh
# print("Tuoi cua ban la:", tuoi)


# bai 4
# chuoi=input("Nhap mot chuoi, tach nhau bang dau phay: ")
# danh_sach = chuoi.split(",")
# danh_sach.sort()
# print("Danh sach sau khi sap xep:")
# for item in danh_sach:
#     print(item.strip(),end=' ') 


# bai 5
# n = int(input("Nhap mot so nguyen duong: "))
# a = 0
# b = 1
# print("Day Fibonacci:", end=' ')
# for i in range(n):
#     print(a, end=' ')
#     c= a + b
#     a = b
#     b = c

# bai1
# x = float(input("nhap x= "))
# xmin = float(input("nhap xmix= "))
# xmax = float(input("nhap xmax= ")) 
# print("x'= ",(x-xmin)/(xmax-xmin))

# bai2
# p = float(input("nhap p= "))
# o = float(input("nhap o= ")) 
# x = float(input("nhap x= "))
# print("z= ",(x-p)/(o))

