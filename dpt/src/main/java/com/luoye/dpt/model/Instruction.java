package com.luoye.dpt.model;

import java.util.Arrays;

/**
 * @author luoyesiqiu
 */
public class Instruction {

    public int getMethodIndex() {
        return methodIndex;
    }

    public void setMethodIndex(int methodIndex) {
        this.methodIndex = methodIndex;
    }

    public int getInstructionDataSize() {
        return instructionDataSize;
    }

    public void setInstructionDataSize(int instructionDataSize) {
        this.instructionDataSize = instructionDataSize;
    }

    public byte[] getInstructionsData() {
        return instructionsData;
    }

    public void setInstructionsData(byte[] instructionsData) {
        this.instructionsData = instructionsData;
    }

    public int getCodeOffset() {
        return codeOffset;
    }

    public void setCodeOffset(int codeOffset) {
        this.codeOffset = codeOffset;
    }

    @Override
    public String toString() {
        return "Instruction{" +
                "methodIndex=" + methodIndex +
                ", codeOffset=" + codeOffset +
                ", instructionDataSize=" + instructionDataSize +
                ", instructionsData=" + Arrays.toString(instructionsData) +
                '}';
    }


    //Corresponding method_idx in dex
    private int methodIndex;
    //Corresponding code_off in dex
    private int codeOffset;
    //instructionsData size
    private int instructionDataSize;
    //insns data
    private byte[] instructionsData;
}
