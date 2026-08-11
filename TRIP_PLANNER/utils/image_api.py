import requests

UNSPLASH_KEY = "YX3NjPEOiDwYZyCU1ktLfxFHL2lLPWxzwPMpkwfuS3U"

def get_place_image(place):
    url = f"https://api.unsplash.com/search/photos?query={place}&client_id={UNSPLASH_KEY}"
    data = requests.get(url).json()
    
    try:
        return data['results'][0]['urls']['small']
    except:
        return "https://via.placeholder.com/800x400?text=No+Image"