def normalize_rating(rating):
    rating = rating.upper()
    number = 0
    try:
        number = float(rating)
    except:
        if "M" in rating:
            rating = rating.replace("M","")
            try:
                number = float(rating)
                number = number*1000000
            except:
                pass
        if "K" in rating:
            rating = rating.replace("K","")
            try:
                number = float(rating)
                number = number*1000
            except:
                pass
    return int(number)