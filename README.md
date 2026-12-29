# Reed-Muller RM(1, m) codes

A Python implementation of first-order Reed-Muller codes RM(1, m). The program encodes data, sends it through a noisy binary symmetric channel, and decodes it with the fast Hadamard transform. It shows how much the code helps compared to sending the same data without encoding.

Each block of `m + 1` message bits is encoded into a codeword of length `2^m`. The code has minimum distance `2^(m-1)`, so it corrects up to `2^(m-2) - 1` errors per block (for example 1 error for `m = 3`, 3 errors for `m = 4`).

## Requirements

- Python 3.12+
- [Pillow](https://pypi.org/project/pillow/) (image input/output)
- `numpy` and `matplotlib` (only for `Experiment.py`)

```
pip install pillow numpy matplotlib
```

## Running

```
python ReedMuller.py
```

The program asks you to choose an input type:

1. **Bit stream.** Enter a sequence of 0s and 1s, at least 3 bits long. The length determines `m` (`m = length - 1`), so the whole input is one block. After the channel corrupts the codeword, you can edit the corrupted codeword by hand to place errors in specific positions.
2. **Text.** Enter text using only Latin letters and spaces. Each character becomes 8 bits, and you choose `m` (`m >= 2`). The program prints the text as received without encoding and the decoded text.
3. **Image.** Enter the file name of an image (for example `image.jpg`) and choose `m`. The program saves two BMP files next to the original: `<name>_withoutEncoding.bmp` (sent without encoding) and `<name>_Decoded.bmp` (encoded, sent, and decoded).

Then enter the bit-flip probability of the channel, a number between 0 and 1 (for example `0.05`).

For text and images, the message is padded at the front with zeros so its length is a multiple of `m + 1`. The padding is removed after decoding.

## Project structure

| File | Contents |
| --- | --- |
| `ReedMuller.py` | Main program and user interaction flow |
| `Encode.py` | Encoding with the generator matrix |
| `Decode.py` | Decoding with the fast Hadamard transform (`H(i, m)` matrices) |
| `Matrix.py` | Generator matrix, matrix multiplication, Kronecker product, identity matrix |
| `Helpers.py` | Channel simulation, text/image to bits conversion, error highlighting |
| `UserInput.py` | Input prompts and validation |
| `Experiment.py` | Measures encoding/decoding time for different `m` and plots the results |
| `Klaidas_taisantys_kodai___Rydo_Miulerio_kodai.pdf` | Report |

## Building the executable

```
pip install pyinstaller
pyinstaller --onefile ReedMuller.py
```

The executable is written to `dist/ReedMuller.exe`.
