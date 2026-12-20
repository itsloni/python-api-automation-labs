
# So for practice for simulation of upload and Download in python Download & use this Jar file : (https://github.com/Madhan-091296/spring-boot-file-upload-download-rest-api-master/blob/master/file-upload-RestAPI.jar)
# Then when you download it and have added it to this folder or the folder your working on in your ide you then ensure java is installed in your local machine
# Then you use this command to run the file  (java -jar file-upload-RestAPI.jar --file.upload-dir=./uploads) and ensure you leave the terminal running cause it now serves as your server.
# Then after that you go to this URL (http://localhost:8080/) that contains where you can now practice the upload and download.
# NOTE: SO NOT USE https! for the above.

import requests
from pathlib import Path
# NOTE FOR PATH LIB BONUS:
#Bonus pathlib shortcut: if you just want to read or write text quickly without even writing
# with open(...), Path("numbers.txt").read_text() and Path("numbers.txt").write_text("123") do it in one line!

BASE_DIR = Path(__file__).resolve().parent.parent.parent


print("HELLOOOOOOOOOO", BASE_DIR)
class TestFileUploadDownload:
    BASE_URL = "http://127.0.0.1:8080"
    file_path1 = BASE_DIR / "numbers.txt"
    file_path2 = BASE_DIR / "manup.txt"
    def test_upload_single_file(self):
        with open(self.file_path1, "rb") as file:
            #file1.read()  Notice we do not use this style to read why? Because requests calls f.read() for you under the hood! SO instead we do below:
            files = {"file" : file} # NOTE: The key is singular file because it's a single file we're uploading.
            req = requests.post(f"{self.BASE_URL}/uploadFile", files=files)
        assert req.status_code == 200, "Upload Failed"
        print(req.status_code)
        data = req.json()
        assert data["fileName"] == "numbers.txt", "Wrong file Name"
        print(data)

    def test_upload_multiple_files(self):
        with open(self.file_path1, "rb") as file1, open(self.file_path2, "rb") as file2:
            files = [("files",file1), ("files", file2)]# NOTE: The key is plural "files" because it's multiple files we're uploading.
            req = requests.post(f"{self.BASE_URL}/uploadMultipleFiles", files=files)
        assert req.status_code == 200, "Wrong upload"
        data = req.json()
        for item in data:
            if item["fileName"] == "manup.txt":
                print("solid")
            if item["fileName"] == "numbers.txt":
                print("nice")
        print(data)

    def test_download_file(self):
        filename = "manup.txt"
        req = requests.get(f"{self.BASE_URL}/downloadFile/{filename}")
        assert req.status_code == 200, "Wrong status code"
        output_path = Path(f"04_files_cookies_headers/uploads/downloaded_{filename}")
        with open(output_path, "wb") as file:
            file.write(req.content)
        data = req.headers
        print("mannnnnnnnnnn downnnnnnn ririr", data)
