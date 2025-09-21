def extract_emails_from_txt(txt_path):
	emails = set()
	with open(txt_path, 'r', encoding='utf-8') as file:
		text = file.read()
		found_emails = re.findall(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+', text)
		emails.update(found_emails)
	return list(emails)
import re
import PyPDF2
from termcolor import colored

def extract_emails_from_pdf(pdf_path):
	emails = set()
	with open(pdf_path, 'rb') as file:
		reader = PyPDF2.PdfReader(file)
		for page in reader.pages:
			text = page.extract_text()
			if text:
				found_emails = re.findall(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+', text)
				emails.update(found_emails)
	return list(emails)

if __name__ == "__main__":
	tipo = input("¿De qué tipo de archivo quieres extraer los emails? (pdf/txt): ").strip().lower()
	ruta = input("Introduce la ruta del archivo: ").strip()
	if tipo == "pdf":
		emails = extract_emails_from_pdf(ruta)
	elif tipo == "txt":
		emails = extract_emails_from_txt(ruta)
	else:
		print(colored("Tipo de archivo no soportado.", "red"))
		emails = []
	if emails:
		print(colored("Correos encontrados:", "green"))
		for email in emails:
			print(colored(email, "blue"))
		with open("emails_extraidos.txt", "w") as f:
			for email in emails:
				f.write(email + "\n")
		print(colored("Exportados a emails_extraidos.txt", "yellow"))
	else:
		print(colored("No se encontraron correos.", "red"))
