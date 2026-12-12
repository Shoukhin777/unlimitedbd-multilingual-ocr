# UnlimitedBD Multilingual OCR

Created and owned by Shoukhin.

Run an explicitly selected local Tesseract OCR engine with bounded language selection and parse its TSV word boxes and confidence values.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Use a separately installed trusted Tesseract executable and licensed language packs. python tool.py example.json --tesseract EXECUTABLE --image IMAGE_FILE performs OCR only when both options are supplied.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Language codes and synthetic TSV fixture; optional trusted image and Tesseract executable.

Output: Recognized word records and coordinates; no automatic translation.

Limitations: Local Tesseract and selected language data required. No OCR accuracy guarantees, remote uploads or arbitrary CLI flags. Live OCR has not been tested unless a compatible executable is available.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Tesseract #Ocr #Multilingual #Documents #ComputerVision #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
