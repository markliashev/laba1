def series(file_name):
    with open(file_name) as s:
        numbers = [int(line.strip()) for line in s if line.strip()]
    num_amt = len(numbers)
    num_sum = sum(numbers)
    num_avg = round(num_sum/num_amt, 3)
    num_rmsdev, num_sqrsum, num_pos, num_neg = 0, 0, 0, 0
    for i in numbers:
        num_sqrsum += i**2
        num_rmsdev += (i - num_avg)**2
        if i>0: num_pos += 1
        elif i<0: num_neg += 1
    num_dsp = round(num_rmsdev/num_amt, 3)
    num_rms = round((num_sqrsum/num_amt)**0.5,3)
    num_sdev = round((num_rmsdev/(num_amt-1))**0.5,3) 
    num_rmsdev = round((num_dsp)**0.5,3)
    return [num_amt, num_sum, num_avg, num_sqrsum,num_rms, num_dsp, num_rmsdev, num_sdev, min(numbers), max(numbers), num_pos, num_neg]