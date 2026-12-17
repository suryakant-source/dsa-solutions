import os

import pytest

from cryptopals import set7
from cryptopals.aes import AES
from cryptopals.util import xor


def test_c49_cbc_mac_forgery():
    mac = set7.CBCMAC()
    message = b"from=alice&to=bob&amount=1000000"[:32]
    tag = mac.mac(message)
    assert mac.verify(message, tag)

    extension = b"&amount=99999999"
    forged = set7.c49_forge(tag, message, extension)
    forged_tag = mac.mac(message[:0] or message)  # placeholder to keep names clear
    # The forged message's tag is recomputed from the original tag:
    block = bytes(16)
    aes = mac.aes
    for i in range(0, len(forged), 16):
        block = aes.encrypt_block(xor(block, forged[i:i + 16]))
    assert mac.verify(forged, block)
    assert forged != message


def test_c50_cbc_mac_collision():
    aes = AES(b"YELLOW SUBMARINE")

    def h(message):
        block = bytes(16)
        for i in range(0, len(message), 16):
            block = aes.encrypt_block(xor(block, message[i:i + 16]))
        return block

    first, second = set7.c50_collision(h)
    assert first != second
    assert h(first) == h(second)


def test_c52_multicollision():
    toy = set7.ToyHash()
    messages, state = set7.c52_multicollision(toy, pairs=4)
    assert len(messages) == 16
    assert len(set(messages)) == 16
    assert {toy.digest(m) for m in messages} == {state}


def test_c53_expandable_messages():
    toy = set7.ToyHash()
    messages, state = set7.c53_expandable_messages(toy, k=3)
    assert len(messages) == 8
    block_counts = {len(m) // 4 for m in messages}
    assert block_counts == set(range(3, 11))        # every length 3..10 blocks once
    assert {toy.digest(m) for m in messages} == {state}
