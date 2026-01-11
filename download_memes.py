import os
import requests
import shutil

# List of meme URLs collected from the Telegram channel
meme_urls = [
    "https://cdn4.telesco.pe/file/Y69LdgBM7534DcCxpBXHGjKEFNjxBeNeaqKLzIZsp1_fPJGRP_iSbFXThHPoO4Et3V20ADkbsGbUL67ZxErdBKqlFvm2cXY8IKt208I1FWpre0iZrtqhDDjkGXZApJXJvj5d2lV_eaQ5YrP18LN_bvv98ysa-vLAjHkH6jk1i3_esZrh53B1HfeTk9FOU79BtA92YRqELKvZRdF5DG6INjGeBz-HpZlwGAWlLPuAyw9wYfHtnMUCfZBzGKbmqKGeKcJJsojjd5wz2r7qQU9u4IEy4KXyY88A7oGvkBXi2-OAOMa5zptyGbXhbfZcNENtq3oP5bSZI7p54pH0Hur5wA.jpg",
    "https://cdn4.telesco.pe/file/G3rjIfIQPvzPO-B1iYJ1tU5nhrbMSVAfMnvOke_F6IMGugu48IB28BoJDIIxd4r_syzBMKLk_mZnjUQGxJZwVg7HiL7j4KfsIU1hf7OCrvxhPYcqsBVW_pwQoy7CFKmRTUjmBFFnB1n0enNqpF1N45G3HNyi10iiPrcbwBJxI7EQTXo07s_UF6sy5cGGewwGvFheRGi-mxTJyUiDYhuJvgPfRz334_yzbtIu_vJ3uNmeU_COmWN7yDl8QvfzQmIK9NJaqwetwm-umr2zunYgbGx98n5bUhQ-D2vYmrgC0nCS_XqOLAq8gN2H3h0aQo_JPw3UD11ryi1UGaMCkUKfYg.jpg",
    "https://cdn4.telesco.pe/file/c01hrA4gPg4wRlbxnIjJOqprA30r4_IL7hFqOjADqgGatiG1AeleE6lVBV0jnE6SJDElQxism02YfNmTwTFqexwFn_MY3MuDxaMJMvCPeWpmnpVWrg1wzK8vkTnc32f68g4h8UofGW8HktqH23B-_mbge-OCcvv4QfDEsFlU3tolGNSbDBhOFcVHPkTExhMAfzn9PucOiQUv5i7AGER0AngXvTr83tlyScs1DT04fuVc4MLXX8hXFWfKm8co9SZKzEEvHUVLIia9A-RZp2Ooc8q2TEBrI9PQJ8RrmbMyP54xbTia1x7oLDza-iKFqrRow3SV5DmqCYhPrAm9VUjPrA.jpg",
    "https://cdn4.telesco.pe/file/p6XaYr3GNCLHVYqKhRXocZq31FXhBURXNiCAvz_gfcfljplegmY2RzLQlmtmtM47AoheUvxV1bN93s29Zj-zRlQxFLRFvwvI-afLbjrz0T0qEsyVzhYIWq7HiuGGfEnFWanGZHK7j_pebyPjpuNRlxPdsLjkP8yEtz2oYWEqR0Dvli3RaMBTwxzskg9xHx-eelhy8wfoiBIImkqhZpBOFqWQ7MXvuddNTYGQLmDETtHl83WXLecJWrL-0YivF4d3KCkX98Q4TP-2ojJ5lcG1v4C79tEh581OiC-zKFkukCvegWIwyuG9WMwbJo3mgTLRFrLeG5yvA2kEY4bNSuA8-A.jpg",
    "https://cdn4.telesco.pe/file/cfYX6XPSNxT0NEtW7ghZ4e6MhJLXF0G7xLN0tylR1Jo8jurzd7t-lvwSD3Fzq0CmOE0R7dKGxHJsvVMq9vqjcToe_e7ObPgPq_tO3Wkg_uQjYQjc7n63q-iKhxPkjaIQCcS1oInxlxFcQAdhRwH-n680MSQza8DSLr2rL-f65dJMT-hQxH6FwWvgCsmIq1aGnts_kKUy-E_kXOZc-rwetqP8m9rdQ5PU3XN8pk69RGSJZTanjXMlRfO9_d2BU6HMCOF6Hz0LvROPMdGhYkaf3FuSMmGyEpx_vFvUPx1EM8zc7kMICyQNe21o6iqWPOqUtoWC03eK64WFpye_3HFRzw.jpg",
    "https://cdn4.telesco.pe/file/R3d5R0N5qF8k5zQ5X5rC5x5e5w5q5u5i5o5p5a5s5d5f5g5h5j5k5l5z5x5c5v5b5n5m.jpg", # Placeholder for more URLs I will add in next batch
]

# Create directory if it doesn't exist
os.makedirs("memes", exist_ok=True)

print(f"Starting download of {len(meme_urls)} memes...")

for i, url in enumerate(meme_urls, 1):
    try:
        response = requests.get(url, stream=True)
        if response.status_code == 200:
            filename = f"memes/{i}.jpg"
            with open(filename, 'wb') as f:
                response.raw.decode_content = True
                shutil.copyfileobj(response.raw, f)
            print(f"✓ Downloaded {filename}")
        else:
            print(f"✗ Failed to download {url}: Status {response.status_code}")
    except Exception as e:
        print(f"✗ Error downloading {url}: {e}")

print("Download complete!")
