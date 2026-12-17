import base64
import pathlib

import pytest

from cryptopals import set1
from cryptopals.util import b64_lines_to_bytes

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"


def test_c1_hex_to_base64():
    out = set1.c1_hex_to_base64(
        "49276d206b696c6c696e6720796f757220627261696e206c696b65206120706f69736f6e6f7573206d757368726f6f6d"
    )
    assert out == "SSdtIGtpbGxpbmcgeW91ciBicmFpbiBsaWtlIGEgcG9pc29ub3VzIG11c2hyb29t"


def test_c2_fixed_xor():
    out = set1.c2_fixed_xor("1c0111001f010100061a024b53535009181c", "686974207468652062756c6c277320657965")
    assert out == "746865206b696420646f6e277420706c6179"


def test_c3_single_byte_xor():
    key, pt = set1.c3_break_single_byte_xor(
        "1b37373331363f78151b7f2b783431333d78397828372d363c78373e783a393b3736"
    )
    assert key == ord("X")
    assert pt == b"Cooking MC's like a pound of bacon"


def test_c4_detect_single_byte_xor():
    index, key, pt = set1.c4_detect_single_byte_xor((DATA / "4.txt").read_text().splitlines())
    assert index == 170          # line 171, 1-based
    assert key == ord("5")
    assert pt == b"Now that the party is jumping\n"


def test_c5_repeating_key_xor():
    """Expected ciphertext is the one printed in the challenge statement."""
    out = set1.c5_repeating_key_xor(
        b"Burning 'em, if you ain't quick and nimble\nI go crazy when I hear a cymbal", b"ICE"
    )
    assert out == (
        "0b3637272a2b2e63622c2e69692a23693a2a3c6324202d623d63343c2a26226324272765272"
        "a282b2f20430a652e2c652a3124333a653e2b2027630c692b20283165286326302e27282f"
    )


def test_c6_break_repeating_key_xor():
    data = b64_lines_to_bytes((DATA / "6.txt").read_text())
    key, pt = set1.c6_break_repeating_key_xor(data)
    assert key == b"Terminator X: Bring the noise"
    assert b"Play that funky music" in pt


def test_c7_aes_ecb_decrypt():
    data = b64_lines_to_bytes((DATA / "7.txt").read_text())
    pt = set1.c7_aes_ecb_decrypt(b"YELLOW SUBMARINE", data)
    assert pt.startswith(b"I'm back and I'm ringin' the bell")


def test_c8_detect_aes_ecb():
    index, repeats = set1.c8_detect_aes_ecb((DATA / "8.txt").read_text().splitlines())
    assert index == 132
    assert repeats > 0
