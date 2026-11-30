# There are 52 students in a class, and each bench can seat 3 students. Write a
# Python program to calculate and print:
# a) How many benches are completely full?
# b) How many students are left over in the incomplete bench?
# c) How many additional students are needed to make a complete group of 3 on the
# last bench?

num_std=52
each_bench=3
bench_full=52//3
fully_completed_bench_with_student=bench_full* 3
remaining=num_std -fully_completed_bench_with_student
needed=each_bench-remaining


print(bench_full)
print(fully_completed_bench_with_student)
print(remaining)
print(needed)

