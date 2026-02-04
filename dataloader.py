import pandas as pd
import os


def load_data():
    dosya_adi = "data.csv"

    if os.path.exists(dosya_adi):  # Dosyanın varlığını kontrol eder
        print(f"{dosya_adi} dosyası bulunuyor.")

        try:
            df = pd.read_csv(dosya_adi, encoding="iso-8859-1")  # Veriyi okur

            df["InvoiceDate"] = pd.to_datetime(
                df["InvoiceDate"]
            )  # Tarih verilerini datetime formatına çevirir

            df["TotalPrice"] = (
                df["Quantity"] * df["UnitPrice"]
            )  # Toplam tutarı hesaplar
            return df

        except Exception as e:
            print(f"Veri yüklenirken hata oluştu: {e}")

            return None

    else:
        print("Veri kaynağı bulunamadı.")

        return None
