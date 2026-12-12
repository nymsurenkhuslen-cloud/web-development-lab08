# Үсгийн давтамжийг тоолох криптоанализын арга

def char_frequency(str1):
    freq_dict = {}
    for n in str1:
        if n in freq_dict:
            freq_dict[n] += 1
        else:
            freq_dict[n] = 1
    return freq_dict

if __name__ == "__main__":
    test_str = "google.com"
    result = char_frequency(test_str)
    
    print("--- Үсгийн давтамж шалгах Туршилт ---")
    print(f"Оролт текст: {test_str}")
    print(f"Давтамжийн үр дүн: {result}")