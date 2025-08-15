# pyconkr2025_odf_hwpx_example
PyCon Korea 2025 ODF(e.g. odt), OOXML(e.g. docx) &amp; HWPX file contents analysis 

## Source code
Python Source code Files
 - odf_inspector.py
 - hwpx_inspector.py
 - docx_inspector.py

## How to run 
 - odf(e.g. odt) file
   ```shell
    python odf_inspector.py <odf file format file(e.g. aaa.odt)>
   ```
 - hwpx file
   ```shell
    python hwpx_inspector.py <hwpx file format file(e.g. aaa.hwpx)>
   ```
 - OOXML(e.g. docx) file
   ```shell
    python hwpx_inspector.py <ooxml file format file(e.g. aaa.docx)>
   ```

### Example photo

1) text contents
![문서 파일의 내용 화면 표시](./image/sample_hello.png)
 - Result of `odf_inspector.py`, `docx_inspector.py` and `hwpx_inspector.py`.
![read text file using python code](./image/output_example1.png)


2) Press room of MSIT(Ministry of Ministry of Science and ICT in South Korea) 정보통신과학기술부의 보도자료

- Link: [과기정통부-산업부 인공 지능 대전환 손잡다](https://www.msit.go.kr/bbs/view.do?sCode=user&mId=307&mPid=208&pageIndex=&bbsSeqNo=94&nttSeqNo=3186135&searchOpt=ALL&searchTxt=)
![Press room of MSIT(Ministry of Ministry of Science and ICT in South Korea) screenshot](./image/sample_msit_pressroom_screenshot.png)

 - Result of odf_inspector.py `samplefile/250815 조간 (보도) 과기정통부-산업부 AI 대전환 손잡다(수정).odt`
  ![run odf inspector](./image/output_msit_odt.png)

 - Result of hwpx_inspector.py `samplefile/250815 조간 (보도) 과기정통부-산업부 AI 대전환 손잡다(수정).hwpx`
  ![run odf inspector](./image/output_msit_hwpx.png)

### Sample file
 - odt files
   - `samplefile/hello_odf_by_libreoffice.odt`
   - `samplefile/250815 조간 (보도) 과기정통부-산업부 AI 대전환 손잡다(수정).odt`
 - hwpx files
   - `samplefile/hello_hwp2022.hwpx`
   - `samplefile/250815 조간 (보도) 과기정통부-산업부 AI 대전환 손잡다(수정).hwpx`
 - docx file
   - `samplefile/hello_word2019.docx`