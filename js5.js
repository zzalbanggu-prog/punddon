function Resize_Frame()
{
	var nCnt = document.frames.length;
	for(var i=0;i<nCnt;i++)	
	{
		var Frame_Body  = document.frames(document.frames(i).name).document.body;
		var Frame_name  = document.getElementById(document.frames(i).name);
	
		if (typeof(Frame_name.auto_size) != "undefined" && Frame_name.auto_size != true)
		{
			Frame_name.style.width = Frame_Body.scrollWidth + (Frame_Body.offsetWidth-Frame_Body.clientWidth);
			Frame_name.style.height = Frame_Body.scrollHeight + (Frame_Body.offsetHeight-Frame_Body.clientHeight);

			if (Frame_name.style.height == "0px" || Frame_name.style.width == "0px")
			{
				Frame_name.style.width = "100%";       //기본 iframe 너비
				Frame_name.style.height = "300px";      //기본 iframe 높이
				window.status = 'iframe resizing fail.';
			}
			else
			{
				window.status = '';
			}
		}
	}
}

function    strChkLen(str, msg, intMax)	{
	var len = str.value.length ;
	intLen = MaxLength(str) ;
	if (intLen > intMax) {
			alert(msg+"은(는) 최대 한글 " + intMax/2 + "자 영문,숫자 " + intMax +"자를 초과하실 수 없습니다");
			return false ;
	}
	return true;
}

function popImg(img){ 
	imgWin=window.open("","","width=0, height=0, resizable=yes"); 
	imgWin.document.write("<html><head><title>Image</title></head>");
	imgWin.document.write("<script>");
	imgWin.document.write("function resizeWin() {");
	imgWin.document.write("var obj = document.getElementById('img');");
	imgWin.document.write("var w = obj.width;");
	imgWin.document.write("var h = obj.height;");

	imgWin.document.write("var winl = (screen.width<w ? 0:((screen.width-w)/2));");
	imgWin.document.write("var wint = (screen.height<h ? 0:((screen.height-h)/2));");
	imgWin.document.write("window.moveTo(winl, wint);");

	imgWin.document.write("window.resizeTo(w + 10, h + 27);");
	imgWin.document.write("}");
	imgWin.document.write("</script>");
	imgWin.document.write("<body topmargin=0 leftmargin=0 onLoad='resizeWin();'>");
	imgWin.document.write("<img src='"+img+"' onclick='self.close()' style=cursor:hand id='img'>");
	imgWin.document.write("</body>");
	imgWin.document.close();
}

function openfull(url, winnm)
{
	var win = window.open(url,winnm,"channelmode=yes,fullscreen,scrollbars");

	return win;
}

function openModal(url,obj,width,height,scroll,resize)
{
	var settings = 'dialogWidth:' + width + 'px';
	settings += '; dialogHeight:' + height + 'px';
	settings += '; scroll:' + scroll;
	settings += '; resizable:' + resize;
	settings += '; border: think';		// border 두께;
	settings += '; help: yes';			// 도움말 아이콘 표시
	settings += '; center: yes';		// 중앙 위치 지정
	settings += '; maximize: yes';		// 최대화 아이콘 표시
	settings += '; minimize: yes';		// 최소화 아이콘 표시
	settings += '; font-size: 12pt';		// 글자관련 css 지정
			
	return window.showModalDialog(url,obj,settings);
/*
dialogHeight:sHeight    대화창을 높이를 단위를 동반하여 지정한다. 
dialogLeft:sXPos    데스크톱에 상대적인 대화창을 수평거리를 픽셀단위로 지정한다. 
dialogTop:sYPos    데스크톱에 상대적인 대화창을 수직거리를 픽셀단위로 지정한다. 
dialogWidth:sWidth    대화창을 너비를 단위를 동반하여 지정한다. 
center:{yes|no|1|0|on|off }    데스크톱에서 대화창을 중앙에 위치시킬 것인가를 지정한다. 디폴트는 yes이다. 
dialogHide:{yes|no|1|0|on|off}    대화창을 인쇄나 인쇄미리보기에서 감출 것인가를 지정한다. 이는 대화창이 안전한 적용에만 해당된다. 디폴트는 no이다. 
edge:{sunken|raised}    대화창 모서리 스타일을 지정한다. 디폴트는 raised이다. 
help:{yes|no|1|0|on|off }    콘덱스트 메뉴에 도움말 아이톤을 디스플레이할 것인가를 지정한다. 디폴트는 yes이다. 
resizable:{ yes|no|1|0|on|off }    대화창의 크기가 조절되는가를 지정한다. 디폴트는 no이다. 
scroll:{yes|no|1|0|on|off}    대화창에서 스크롤되는가를 지정한다. 디폴트는 yes이다. 
status:{yes|no|1|0|on|off}    대화창에서 상태바가 디스플레이되는가를 지정한다. 안전하지 않은 대화창에서 디폴트는 yes이고, 안전한 대화창에서는 no이다. 
unadorned:{yes|no|1|0|on|off}    대화창에서 테두리 색상을 디스플레이할 것인가를 지정한다. 이는 대화창이 안전한 적용에만 해당된다. 디폴트는 no이다. 
*/
}

function openwin(url,winnm,width,height,scroll,resize)	{
	var winl = (screen.width-width)/2;
	var wint = (screen.height-height)/2;
	var settings  ='height='+height+',';
	settings +='width='+width+',';
	settings +='top='+wint+',';
	settings +='left='+winl+',';
	settings +='scrollbars='+scroll+',';
	if (resize == true)	{	settings +='toolbar=no,location=no,directories=no,status=yes,resizable=yes,menubar=no';	}
	else	{	settings +='toolbar=no,location=no,directories=no,status=yes,resizable=no,menubar=no';	}
	var win = window.open(url,winnm,settings);
	if (url.substring(0,4) != "http")
	if(parseInt(navigator.appVersion) >= 4)	{	win.window.focus();	}
	win.window.resizeTo(width,height);

	return win;
}
function openTopWin(url,winnm,width,height,scroll,resize)	{
	var winl = 0;
	var wint = 0;
	var settings  ='height='+height+',';
	settings +='width='+width+',';
	settings +='top='+wint+',';
	settings +='left='+winl+',';
	settings +='scrollbars='+scroll+',';
	if (resize == true)	{	settings +='toolbar=no,location=no,directories=no,status=yes,resizable=yes,menubar=no';	}
	else	{	settings +='toolbar=no,location=no,directories=no,status=yes,resizable=no,menubar=no';	}
	var win = window.open(url,winnm,settings);
	if (url.substring(0,4) != "http")
	if(parseInt(navigator.appVersion) >= 4)	{	win.window.focus();	}
	win.window.resizeTo(width,height);
	return win;
}
String.prototype.trim = function()	{ return this.replace(/(^\s*)|(\s*$)/g, ""); }

String.prototype.replaceAll = function(str1, str2) {
  var temp_str = "";
  if (this.trim() != "" && str1 != str2) {
    temp_str = this.trim();
    while (temp_str.indexOf(str1) > -1){
      temp_str = temp_str.replace(str1, str2);
    }
  }
  return temp_str;
}

function ChkForm(frmEl)	{
	var FElements = frmEl.elements;
	var nCnt = FElements.length;
	for(var i=0;i<nCnt;i++)	
	{
		if (typeof(FElements[i].exp) != "undefined" && FElements[i].exp != "")	
		{
			if(FElements[i].type == "text")	
			{
				FElements[i].value = ltrim(rtrim(FElements[i].value));
				if(!ChkText(FElements[i]))	
				{
					FElements[i].focus();
					return;	
				}
			}
			else if(FElements[i].type == "password")	
			{
				if (FElements[i].ctype.toUpperCase() == "REPASS")	
				{
					if(!ChkPassword(FElements[i],FElements[i+1]))	
					{
						FElements[i].focus();
						return;
					}
				} 
				else 
				{
					if(!ChkPassword(FElements[i],""))	
					{
						FElements[i].focus();
						return;
					}
				}
			}
			else if(FElements[i].type == "radio")	
			{
				if (!ChkRadio(FElements[i],FElements))	
				{
					FElements[i].focus();
					return ;
				}
			}
			else if(FElements[i].type == "checkbox")	
			{
				if (!ChkBox(FElements[i],FElements))	
				{
					FElements[i].focus();
					return ;
				}
			}
			else if(FElements[i].tagName == "SELECT")	
			{
				if(typeof(FElements[i].exp) != "undefined") 
				{
					var ctype = "NN";

					if(typeof(FElements[i].ctype) != "undefined")
					{
						if (FElements[i].ctype == "")
							ctype = "NN";
						else
							ctype = FElements[i].ctype;
					}

					if(FElements[i].options[FElements[i].selectedIndex].value == "" && ctype=="NN")	
					{
						alert(FElements[i].exp+"을(를) 선택해주세요.");
						return;
					}
				}
			}
			else if(FElements[i].type == "file")	
			{
				if (FElements[i].ctype.toUpperCase() == "IMG" && !chkImgRegExp(FElements[i]))	
				{
					FElements[i].focus();
					return;
				}
				else if (FElements[i].ctype.toUpperCase() == "DOC" && !chkDocRegExp(FElements[i]))	
				{
					FElements[i].focus();
					return;
				}
				else	
				{
					if (FElements[i].value == "")	
					{
						alert(FElements[i].exp + "을(를) 첨부해 주세요.");
						FElements[i].focus();
						return;
					}
				}
			}
			else if(FElements[i].type == "textarea")	
			{
				if (typeof(FElements[i].exp) != "undefined")	
				{
					var strCtype = "NN";
					if ( typeof(FElements[i].ctype) != "undefined" )
						strCtype = FElements[i].ctype.toUpperCase();

					var len = FElements[i].value.length ;
					if (len < 1 && strCtype=="NN" ) 
					{
						alert(FElements[i].exp+"을(를) 입력해 주세요.");
						FElements[i].focus();
						return false;
					}
					var intMax = FElements[i].maxlength;
					var msg = FElements[i].exp;
					if(typeof(FElements[i].ctype) != "undefined")   
					{
						intLen = MaxLength(FElements[i]) ;
						if (intLen > intMax) 
						{
							alert(msg+"은(는) 최대 한글 " + intMax/2 + "자 영문,숫자 " + intMax +"자를 초과하실 수 없습니다\n\n현재 입력된 글자수는 "+intLen+"자 입니다");
							FElements[i].focus();
							return false;
						}
					} 
					else 
					{
						intLen = MaxLength(FElements[i]) ;
						if (intLen > intMax) 
						{
							alert(msg+"은(는) 최대 한글 " + intMax/2 + "자 영문,숫자 " + intMax +"자를 초과하실 수 없습니다\n\n현재 입력된 글자수는 "+intLen+"자 입니다");
							FElements[i].focus();
							return false;
						}
						if (FElements[i].value.charAt(0) == " " ) 
						{
							alert(FElements[i].exp + "에는 공백 입력이 불가능합니다.");
							FElements[i].focus();
							return false;
						}
					}
				}
			}
			else if(FElements[i].type == "file")	{}
		}
	}
	return true;
}

function	ChkText(fname)	{
	var strCtype = "NN";

	if ( typeof(fname.ctype) != "undefined" )
		strCtype = fname.ctype.toUpperCase();

	if (typeof(fname.ctype) == "undefined")	return strChk(fname, fname.exp, fname.maxLength, strCtype);
	else if (strCtype == "NNINT")			return chkInt(fname, fname.exp,"NN");
	else if (strCtype == "INT")				return chkInt(fname, fname.exp,"N");
	else if (strCtype == "NNFLOAT")			return chkFloat(fname, fname.exp,"NN");
	else if (strCtype == "FLOAT")			return chkFloat(fname, fname.exp,"N");
	else if (strCtype == "MAIL")			return chkMail(fname, "N");
	else if (strCtype == "NNMAIL")			return chkMail(fname, "NN");
	else if (strCtype == "ID")				return chkId(fname);
	else if (strCtype == "TEL")				return chkTel(fname, fname.exp, fname.maxLength);
	else if (strCtype == "NCOMMA")			return strChkNC(fname, fname.exp, fname.maxLength, "NC");
	else if (strCtype == "NOEXP")			return strChkNoExp(fname, fname.exp, fname.maxLength, fname.noexp, "N");
	else if (strCtype == "NNNOEXP")			return strChkNoExp(fname, fname.exp, fname.maxLength, fname.noexp, "NN");
	else if (strCtype == "LEN")				return strChkLen(fname, fname.exp, fname.maxLength);
	else if (strCtype == "BIZ")				return check_busino(fname);
	else if (strCtype == "SSN")				return check_juminno(fname.value);
	else									return strChk(fname, fname.exp, fname.maxLength, strCtype);
}
function	ChkPassword(fname1,fname2)	{
	var strCtype = "NN";

	if ( typeof(fname1.ctype) != "undefined" )
		strCtype = fname1.ctype.toUpperCase();

	if (fname1.ctype.toUpperCase() == "REPASS")		return chkStringDiff(fname1, fname2);
	else											return strChk(fname1, fname1.exp, fname1.maxLength, strCtype);
}
function	ChkRadio(fname,frm)	{
	var nRadioCnt = 0;
	var objRadio = eval("frm."+fname.name);
    for (var j=0;j<objRadio.length ;j++ )	{	if (objRadio[j].checked)	++nRadioCnt;	}

    if (nRadioCnt == 0)	{
		alert(fname.exp+"중에 하나는 반드시 선택하셔야 됩니다.");
		return false;
	}
	return true;
}
function	ChkBox(fname,frm)	{
	var nCheckBoxCnt = 0;
	var objCheckBox = eval("frm."+fname.name);
    if(typeof(objCheckBox.length) == "undefined") {    if(objCheckBox.checked)    ++nCheckBoxCnt;     }
    else    {   for (var j=0;j<objCheckBox.length ;j++ )	{	if (objCheckBox[j].checked)	++nCheckBoxCnt;	}   }
    if (nCheckBoxCnt == 0)	{
		alert(fname.exp+"중에 하나는 반드시 선택하셔야 됩니다.");
		return false;
	}
	return true;
}
function	chkStringDiff(diff1, diff2)	{
	if(!strChk(diff1, diff1.exp, diff1.maxLength))	return false;
	if(diff1.value != diff2.value)	{
		alert(diff1.exp+"가 서로 다릅니다.\n 다시 확인해 주세요.");
		return false;
	}
	return true;
}
function	chkMail(obj, type)	{
    var len = obj.value.length ;
	if (len < 1 && type == "NN") {
		alert(obj.exp+"을 입력해 주세요.");
		return false;
	}
    comIndex=obj.value.indexOf(",");
	aIndex=obj.value.indexOf("@");
	dotIndex=obj.value.indexOf(".");
	len = obj.value.length;
	if(len==0)	{
	}
	else if(comIndex=="-1" && aIndex > 1 && dotIndex>3 && aIndex < (dotIndex-1))	{	return true;	}
	else	{
		alert("이메일 주소를 정확히 입력해주세요" );
		return false ;
	}
	return true;
}
function	chkId(obj)	{
	if (obj.value.length < 4 || obj.value.length > obj.maxLength) {
		alert("회원ID는 4글자 이상, "+ obj.maxLength +"글자 이하입니다.");
		return false ;
	}
	for (i = 0; i < obj.value.length; i++)	{
		if (obj.value.charAt(i) >= '0' && obj.value.charAt(i) <= '9')		{	continue;	}
		else if (obj.value.charAt(i) >= 'a' && obj.value.charAt(i) <= 'z')	{	continue;	}
		else if (obj.value.charAt(i) >= 'A' && obj.value.charAt(i) <= 'Z')	{	continue;	}
		else if (obj.value.charAt(i) == '_' || obj.value.charAt(i) == '-')	{	continue;	}
//		else if (obj.value.charAt(i) == '_' || obj.value.charAt(i) == '-' || obj.value.charAt(i) == '*' || obj.value.charAt(i) == '@' || obj.value.charAt(i) == '#' || obj.value.charAt(i) == '$' || obj.value.charAt(i) == '+')	{	continue;	}
		else {
			alert("ID에는 영문자, 숫자만 사용하실 수 있습니다.");
			obj.focus();
			return false;
		}
	}
	return true;
}
function	chkImgRegExp(fname)	{
	var strRegExp,strPatten;
	strRegExp = "(\.gif)|(\.jpg)|(\.jpeg)(\.GIF)|(\.JPG)|(\.JPEG)";
	strPatten = fname.value.match(strRegExp);
	if(strPatten == null)	{
		alert(fname.exp + "의 형식이 아닙니다.\n다시 확인하시기 바랍니다.");
		return false;
	}
	return true;
}

function	chkImgRegExp(fname, exp)	{
    if(fname.value == "")   return true;
    var strRegExp,strPatten;
	strRegExp = "(\.gif)|(\.jpg)|(\.jpeg)(\.GIF)|(\.JPG)|(\.JPEG)";
	strPatten = fname.value.match(strRegExp);
	if(strPatten == null)	{
		alert(exp + "의 형식이 아닙니다.\n다시 확인하시기 바랍니다.");
		return false;
	}
	return true;
}

function	chkDocRegExp(fname)	{
	var strRegExp,strPatten;
	strRegExp = "(\.htm)|(\.html)";
	strPatten = fname.value.match(strRegExp);
	if(strPatten == null)	{
		alert(fname.exp + "의 형식이 아닙니다.\n다시 확인하시기 바랍니다.");
		return false;
	}
	return true;
}
function strChk(str, msg, intMax, strCtype)	{
    var len = str.value.length ;
	if (len < 1 && strCtype == "NN") {
		alert(msg+"을 입력해 주세요.");
		return false;
	}
	intLen = MaxLength(str) ;
	if (intLen > intMax) {
			alert(msg+"은(는) 최대 한글 " + intMax/2 + "자 영문,숫자 " + intMax +"자를 초과하실 수 없습니다");
			return false ;
	}
	//if (str.value.charAt(0) == " " ) {
	//	alert(msg + "에는 공백 입력이 불가능합니다.");
	//	return false ;
	//}
	
	return true;
}
function strChkNC(str, msg, intMax, commaChk)	{
	if(strChk(str, msg, intMax)){
		if(commaChk == "NC"){
			comIndex = str.value.indexOf(",");
			if (comIndex != -1) { alert(msg+"에 ','을 사용할수 없습니다."); return false;}
		}
	}
	else	return false;
	return true;
}
function strChkNoExp(str, msg, intMax, strNoExp, type)	{
	if(strChk(str, msg, intMax, type)){
		if(strNoExp.length > 0) {
			for ( i=0; i< strNoExp.length ;i++)
			{
				var szCode = strNoExp.substr(i,1) ;
				comIndex = str.value.indexOf(szCode);
				if (comIndex != -1) { alert(msg+"에 '"+szCode+"'을 사용할수 없습니다."); return false;}
			}
		}
	}
	else return false;
	return true;
}
function    strChkLen(str, msg, intMax)	{
	var len = str.value.length ;
	intLen = MaxLength(str) ;
	if (intLen > intMax) {
			alert(msg+"은(는) 최대 한글 " + intMax/2 + "자 영문,숫자 " + intMax +"자를 초과하실 수 없습니다");
			return false ;
	}
	return true;
}
function MaxLength(str)	{
	var intCount,jj;
	intCount = 0 ;
	for ( jj=0; jj< str.value.length ;jj++)
	{
		var strCode = str.value.substr(jj,1) ;
		var intCode = strCode.charCodeAt() ;
		if (intCode==34 || intCode==39 || intCode==44)	intCount += 5 ;
		else if (intCode==10 || intCode==13)			intCount += 2 ;
		else if (intCode >= 65383 && intCode <= 65437)	intCount += 1;
		else if (intCode >= 12288 )						intCount += 2 ;
		else 											intCount += 1 ;
	}
	return intCount ;
}
function  chkInt(n, sz,type)	{
	n.value = n.value.trim();
	if (isNaN(n.value))	{
		alert(sz + "에는 숫자만 들어갈 수 있습니다.");
		n.value = "";
		return false;
	}
	else if ( n.value == "" && type == 'NN')	{
		alert(sz + "을 입력해 주세요.");
		return false;
	}
	else if (n.value.indexOf(".") != -1 ) {
		alert(sz + "에는 정수만 입력 가능합니다.");
		return false;
	}
	else if ( parseInt(n.value) < 0 )		{
		alert(sz + "에는 0 이상이어야 됩니다.");
		return false;
	}
	return true ;
}
function  chkFloat(n, sz, type)	{
	n.value = n.value.trim();
	if (isNaN(n.value))	{
		alert(sz + "에는 숫자만 들어갈 수 있습니다.");
		return false;
	}
	else if ( n.value == "" && type == 'NN')	{
		alert(sz + "을 입력해 주세요.");
		return false;
	}
	else if ( parseInt(n.value) < 0 )		{
		alert(sz + "에는 0 이상이어야 됩니다.");
		return false;
	}
	return true ;
}

function  chkTel(obj, sz, maxLen)	{
	var aIndex;
	aIndex=obj.value.split("-");
	len = obj.value.length;
	if(len==0)	{

	}
	else if (len < maxLen+2)	{
		alert( sz + "을 " + maxLen + "자리 이상 입력해주세요.");
		return false ;
	}
	else if( aIndex.length == 3)	{	return true;}
	else	{
		alert( sz + "을 정확히 입력해 주세요.");
		return false ;
	}
	return true;
}
function chkstring(str)		{
	var len,str1,i;
	var len = str.length;
	for (i = 0 ; i < len ; i++){	str = str.replace(' ','');	}
	return str;
}
function chkCheckBox(chkEl, valEl)	{
	var szTemp = "";
	if( typeof(chkEl.length) == "undefined" )	{
			if( chkEl.checked  == true )		return valEl.value;
	} else {
		for( i = 0; i < chkEl.length ; i++ )
			if( chkEl[i].checked  == true )		szTemp += valEl[i].value+",";
		if( szTemp != "")	szTemp = szTemp.substring(0, szTemp.length-1);
	}
	return szTemp;
}
function getCheckedCnt(chkEl)   {
    var nCnt = 0;
    if( typeof(chkEl) == "undefined")   return 0;
    if( typeof(chkEl.length) == "undefined")    {
        if(chkEl.checked  == true)   return 1;
        else return 0;
    }   else    {
			for( i = 0; i < chkEl.length ; i++ )
				if( chkEl[i].checked  == true )		nCnt++;
		}
    return nCnt;
}

function getCheckBoxCnt(chkEl)   {
    var nCnt = 0;
    if( typeof(chkEl) == "undefined")   return 0;
    if( typeof(chkEl.length) == "undefined")    {
        return 1;
    }   else    {
		for( i = 0; i < chkEl.length ; i++ )    nCnt++;
	}
    return nCnt;
}

var _bChecked = false;
function chkAll(chkEl, bChecked)	{
    if(typeof(bChecked) != "undefined") _bChecked = !bChecked;
    if(typeof(chkEl) == "undefined")	return;
    _bChecked = !_bChecked;
    if(typeof(chkEl.length) == "undefined")	chkEl.checked = _bChecked;
    else	{
        for(rownum=0; rownum < chkEl.length; rownum++) {
            chkEl[rownum].checked = _bChecked;
        }
    }
}

function getMaxValue(valEl)		{
		var nMax = 0;
    if( !valEl )   return nMax;
    if( !valEl.length)    {
        if(valEl.value && !isNaN(valEl.value))	nMax = parseInt(valEl.value);
    }   else    {
			for( i = 0; i < valEl.length ; i++ )
				if(!isNaN(valEl[i].value) && nMax < parseInt(valEl[i].value))	nMax = parseInt(valEl[i].value);
		}
    return nMax;
}

function getValueCnt(valEl, value)		{
		var nCnt = 0;
    if( !valEl )   return nCnt;
    if( !valEl.length)    {
        if(!value || valEl.value == value)	nCnt++;
    }   else    {
		for( i = 0; i < valEl.length ; i++ )
			if(!value || valEl[i].value == value)	nCnt++;
		}
    return nCnt;
}

function isValueDuplicated(valEl)		{
	if( !valEl || !valEl.length)		return false;
	for( i = 0; i < valEl.length ; i++ )	{
			if(!valEl[i].value)		continue;
			for( j = 0; j < valEl.length ; j++ )		{
					if(i == j || !valEl[j].value)	continue;
					if(valEl[i].value == valEl[j].value)	return true;
			}
	}
	return false;
}

/**
 * 동적으로 Row를 추가한다.
 * @param   String  tableID       Row를 추가할 Table의 ID
 * @param   String  rowID    			Row의 Target Tr의 ID
 */
function insertRow(tableID, rowID)  {
  var oTable = document.getElementById(tableID);
  var TR = document.getElementById(rowID);
  var oRow = oTable.insertRow();
  if(TR.bgColor) 	oRow.bgColor = TR.bgColor;
  if(TR.style.cssText)  oRow.style.cssText = TR.style.cssText;
  if(TR.onmouseover)  oRow.onmouseover = TR.onmouseover;
  if(TR.onmouseout)  oRow.onmouseout = TR.onmouseout;
  if(oRow.style.display == 'none') oRow.style.display = 'block';
  var nCellCnt = TR.childNodes.length;
  for(i = 0; i < nCellCnt; i++)
  {
    oCell = oRow.insertCell();
    if(TR.childNodes[i].height)  oCell.height = TR.childNodes[i].height;
    if(TR.childNodes[i].align)  oCell.align = TR.childNodes[i].align;
    oCell.innerHTML = TR.childNodes[i].innerHTML;
  }
}

/**
 * 팝업창에서 선택한 MultiRow를 opener의 Table에 추가한다.
 * @param   String  tableID       Row를 추가할 opener Table의 ID
 * @param   String  rowID    			Row의 opener Target Tr의 ID
 * @param   String  checkboxName  팝업창에서 선택한 checkbox의 이름
 */
function insertMultiRow(tableID, rowID, checkboxName, targetObj)
{
  var oRows = document.getElementById(tableID).rows;
  var checkboxs = document.getElementsByName(checkboxName);
  var checkboxSize = checkboxs.length-1;
  var count = 0;
  var oNode;

  while(count <= checkboxSize){
    if(checkboxs[count].checked) {
    	if(!isDuplicateRow(checkboxs[count], targetObj))	{
	  	  do {
	  			oNode = checkboxs[count].parentNode;
	  	  } while(oNode.nodeName == 'TR')	{
					oNode = oNode.parentNode;
	  		}
	  		oTr = oRows[oNode.rowIndex];
	  		targetObj.insertObjRow(tableID, rowID, oTr);
	  	}
	}
		count++;
  }
}

function insertDiffMultiRow(tableID, openerTableID, openerRowID, valueID, checkboxName, targetObj)
{
  var oRows = document.getElementById(tableID).rows;
  var checkboxs = document.getElementsByName(checkboxName);
  var valueIDs = document.getElementsByName(valueID);
  var checkboxSize = checkboxs.length-1;
  var count = 0;
  var oNode;

  while(count <= checkboxSize){
    if(checkboxs[count].checked) {
    	if(!isDuplicateRow(valueIDs[count], targetObj))	{
	  	  do {
	  			oNode = checkboxs[count].parentNode;
	  	  } while(oNode.nodeName == 'TR')	{
					oNode = oNode.parentNode;
	  		}
	  		oTr = oRows[oNode.rowIndex];
	  		targetObj.insertObjRow(openerTableID, openerRowID, oTr);
	  	}
		}
		count++;
  }
}

function showYYYYyn(objSelect)  {
    var frm = searchForm;
    var yyyy = objSelect.value;

    if(yyyy == "PRJT_NAME" || yyyy == "TASK_NAME" || yyyy == "TASK_DTAL_NAME" )  {
        // showYYYY.style.visibility = "visible";
        showYYYY.style.display = "block";
    } else {
        // showYYYY.style.visibility = "hidden";
        showYYYY.style.display = "none";
    }
}

/**
 * 팝업창에서 선택한 Row의 값을 opener의 Row에 설정한다.
 * @param   String  tableID       Row를 추가할 opener Table의 ID
 * @param   String  rowID    			Row의 opener Target Tr의 ID
 * @param   String  radioboxName  팝업창에서 선택한 radiobox의 이름
 */
function setRow(tableID, rowID, radioboxName, targetObj)
{
  var oRows = document.getElementById(tableID).rows;
  var radioboxs = document.getElementsByName(radioboxName);
  var radioboxSize = radioboxs.length-1;
  var count = 0;
  var oNode;

  while(count <= radioboxSize){
    if(radioboxs[count].checked) {
  	  do {
  			oNode = radioboxs[count].parentNode;
  	  } while(oNode.nodeName == 'TR')	{
				oNode = oNode.parentNode;
  		}
  		oTr = oRows[oNode.rowIndex];
  		targetObj.updateObjRow(rowID, oTr);
  		break;
		}
		count++;
  }
}

/**
 * 선택한 Row객체의 값으로  Target Row의 값을 수정한다.
 * @param   String  rowID    			Row의 Target Tr의 ID
 * @param   String  oTr    			  Row의 Source Tr 객체
 */
function updateObjRow(rowID, oTr)  {
  var TR = document.getElementById(rowID);
  var srcTr = oTr;
  var oTrNodes = TR.childNodes;
  var oSrcTrNodes = srcTr.childNodes;
  for(i = 0; i < oTrNodes.length; i++)
  {
		for(j = 0; j < oSrcTrNodes.length; j++)	{
			if(oTrNodes[i].id != '' && oTrNodes[i].id == oSrcTrNodes[j].id) {
				oTrNodes[i].innerHTML = oSrcTrNodes[j].innerHTML;
			}

			var oTdNodes = oTrNodes[i].childNodes;
			var oSrcTdNodes = oSrcTrNodes[j].childNodes;
			for(n = 0; n < oTdNodes.length; n++)	{
				for(m = 0; m < oSrcTdNodes.length; m++)	{
					if(oTdNodes[n].id && oTdNodes[n].id == oSrcTdNodes[m].id) {
						oTdNodes[n].value = oSrcTdNodes[m].value;
					}
				}
			}
	  }
  }
}

/**
 * 선택한 Row객체를 Table에 추가한다.
 * @param   String  tableID       Row를 추가할 Table의 ID
 * @param   String  rowID    			Row의 Target Tr의 ID
 * @param   String  oTr    			  Row의 Source Tr 객체
 */
function insertObjRow(tableID, rowID, oTr)  {
  var oTable = document.getElementById(tableID);
  var TR = document.getElementById(rowID);
  var srcTr = oTr;
  var oRow = oTable.insertRow();
  if(TR.bgColor)	oRow.bgColor = TR.bgColor;
  if(TR.style.cssText)	oRow.style.cssText = TR.style.cssText;
  if(TR.onmouseover)	oRow.onmouseover = TR.onmouseover;
  if(TR.onmouseout)  oRow.onmouseout = TR.onmouseout;
  if(oRow.style.display == 'none') oRow.style.display = 'block';

  if(TR.onpropertychange)
  		oRow.onpropertychange = TR.onpropertychange;

  var oTrNodes = TR.childNodes;
  var oSrcTrNodes = srcTr.childNodes;
  for(i = 0; i < oTrNodes.length; i++)
  {
  	oCell = oRow.insertCell();
  	oCell.height = oTrNodes[i].height;
  	oCell.align = oTrNodes[i].align;
	oCell.style.cssText = oTrNodes[i].style.cssText;
	oCell.className = oTrNodes[i].className;
    oCell.innerHTML = oTrNodes[i].innerHTML;
    if(oTrNodes[i].id != '') oCell.id = oTrNodes[i].id;

		for(j = 0; j < oSrcTrNodes.length; j++)	{
			if(oCell.id != '' && oCell.id == oSrcTrNodes[j].id) {
				oCell.innerHTML = oSrcTrNodes[j].innerHTML;
			}

			var oTdNodes = oCell.childNodes;
			var oSrcTdNodes = oSrcTrNodes[j].childNodes;
			for(n = 0; n < oTdNodes.length; n++)	{
				for(m = 0; m < oSrcTdNodes.length; m++)	{
					if(oTdNodes[n].id && oTdNodes[n].id == oSrcTdNodes[m].id) {
						oTdNodes[n].value = oSrcTdNodes[m].value;
					}
				}
			}
	  }
  }
}

/**
 * 팝업창에서 선택한 Row와 opener의 Row의 중복값 체크를 수행한다.
 * @param   checkbox object  checkbox       중복값 체크를 수행할 checkbox object
 */
function isDuplicateRow(checkbox, targetObj)	{
	var bDuplicate = false;
	var checkboxs = targetObj.document.getElementsByName(checkbox.name);
	if( !checkboxs.length ) {
		if(checkboxs.value == checkbox.value)
			bDuplicate = true;
	} else {
		for(i = 0; i < checkboxs.length; i++)	{
			if(checkboxs[i].value == checkbox.value)	{
				bDuplicate = true;
				break;
			}
		}
	}
	return bDuplicate;
}

/**
 * Row에 설정된 값을 reset 한다.
 * @param   String  RowID       	reset할 row의 ID
 * @param   int  		remainRowCount  남겨둘 Row Count
 */
function resetRow(rowID)	{
	var oTr = document.getElementById(rowID);
	var oTrNodes = oTr.childNodes;
	for(i = 0; i < oTrNodes.length; i++)
  {
		if(oTrNodes[i].id != '') {
				oTrNodes[i].innerHTML = "";
		}
		var oTdNodes = oTrNodes[i].childNodes;
		for(j = 0; j < oTdNodes.length; j++)	{
			if(oTdNodes[j].value) {
				oTdNodes[j].value = "";
			}
		}
  }
}

/**
 * Table의 마지막 Row 하나를 삭제한다.
 * @param   String  tableID       	Row를 삭제할 Table의 ID
 * @param   int  		remainRowCount  남겨둘 Row Count
 */
function deleteRow(tableID, remainRowCount){
	var oTable = document.getElementById(tableID);
	var rows = oTable.rows;
	if(rows.length > remainRowCount)
		oTable.deleteRow();
}

/**
 * Table의 Row를 선택적으로 삭제한다.
 * @param   String  tableID       	Row를 삭제할 Table의 ID
 * @param   int  	startRow  endRow 삭제할 Row 
 */
function deleteRowS(tableID, startRow, endRow){
	var oTable = document.getElementById(tableID);
	var rows = oTable.rows;

	if ( startRow == '' || startRow == null )
		startRow = 0;//파라미터값이 없으면 처음부터
	if ( endRow == '' || endRow == null )
		endRow = rows.length;//파라미터값이 없으면 끝까지

	for (i=endRow; i>startRow; i--)
	{
		oTable.deleteRow();
	}
}

/**
 * Table의 선택된 Row를 삭제한다.
 * @param   String  tableID       	Row를 삭제할 Table의 ID
 * @param   String  checkboxName  	선택한 Row의 checkbox의 이름
 */
function deleteCheckedRow(tableID, checkboxName){
	var oTable = document.getElementById(tableID);
	var checkboxs = document.getElementsByName(checkboxName);
    var checkboxSize = checkboxs.length-1;
    var count = 0;
    while(count <= checkboxSize) {
    if(checkboxs[count].checked){
    	var oNode;
    	do {
    		oNode = checkboxs[count].parentNode;
    	} while(oNode.nodeName == 'TR')	{
				oNode = oNode.parentNode;
    	}
    	oTable.deleteRow(oNode.rowIndex);
	  	checkboxSize= checkboxs.length-1;
		}else{
	  	count++;
		}
	}
}

/**
 * Table의 선택된 Row를 삭제하고 상위 연결된 Table의 값을 체크하여 관계뙨 Row도 삭제한다.
 * @param   String  tableID       	Row를 삭제할 Table의 ID
 * @param   String  checkboxName  	선택한 Row의 checkbox의 이름
 */
function deleteCheckedRowAndUpper(tableID, checkboxName, relationIDName, upperTableID, upperIDNAme){
	var oTable = document.getElementById(tableID);
	var checkboxs = document.getElementsByName(checkboxName);
    var checkboxSize = checkboxs.length-1;
    var count = 0;
    while(count <= checkboxSize) 
	{
		if(checkboxs[count].checked)
		{
			var oNode;
			do {
				oNode = checkboxs[count].parentNode;
			} while(oNode.nodeName == 'TR')	{
					oNode = oNode.parentNode;
			}
			oTable.deleteRow(oNode.rowIndex);
			checkboxSize= checkboxs.length-1;
		}else{
	  		count++;
		}
	}

	var oUpperTable = document.getElementById(upperTableID);
	var relationIDs = document.getElementsByName(relationIDName);
	var upperIDs = document.getElementsByName(upperIDNAme);
	var cnt = 0;

	for(i=0; i<upperIDs.length; i++)
	{
		for(j=0; j<relationIDs.length; j++)
		{
			cnt = 0;

			if ( upperIDs[i].value == relationIDs[j].value )
			{
				cnt++;
				break;
			}
		}

		if ( cnt == 0 )
		{
			var oNode;
			do {
				oNode = upperIDs[i].parentNode;
			} while(oNode.nodeName == 'TR')	{
					oNode = oNode.parentNode;
			}
			oUpperTable.deleteRow(oNode.rowIndex);
			i = i - 1;
		}
	}
}

// 재외국인 번호 체크
function check_fgnno(fgnno) {
        var sum=0;
        var odd=0;
        buf = new Array(13);
        for(i=0; i<13; i++) { buf[i]=parseInt(fgnno.charAt(i)); }
        odd = buf[7]*10 + buf[8];
        if(odd%2 != 0) { return false; }
        if( (buf[11]!=6) && (buf[11]!=7) && (buf[11]!=8) && (buf[11]!=9) ) {
                return false;
        }
        multipliers = [2,3,4,5,6,7,8,9,2,3,4,5];
        for(i=0, sum=0; i<12; i++) { sum += (buf[i] *= multipliers[i]); }
        sum = 11 - (sum%11);
        if(sum >= 10) { sum -= 10; }
        sum += 2;
        if(sum >= 10) { sum -= 10; }
        if(sum != buf[12]) { return false }
        return true;
}

// 주민번호 체크
function check_juminno(juminno) {
        if(juminno=="" || juminno==null || juminno.length!=13) {
                alert("주민등록번호를 입력해 주십시요.");
                return false;
        }
        var jumin1 = juminno.substr(0,6);
        var jumin2 = juminno.substr(6,7);
        var yy           = jumin1.substr(0,2);        // 년도
        var mm     = jumin1.substr(2,2);        // 월
        var dd     = jumin1.substr(4,2);        // 일
        var genda  = jumin2.substr(0,1);        // 성별
        var msg, ss, cc;

        // 숫자가 아닌 것을 입력한 경우
        if (!isNumeric(jumin1)) {
                alert("주민등록번호 앞자리를 숫자로 입력하세요.");
                return false;
        }
        // 길이가 6이 아닌 경우
        if (jumin1.length != 6) {
                alert("주민등록번호 앞자리를 다시 입력하세요.");
                return false;
        }
        // 첫번째 자료에서 연월일(YYMMDD) 형식 중 기본 구성 검사
        if (yy < "00" || yy > "99" ||
                mm < "01" || mm > "12" ||
                dd < "01" || dd > "31") {
                alert("주민등록번호 앞자리를 다시 입력하세요.");
                return false;
        }
        // 숫자가 아닌 것을 입력한 경우
        if (!isNumeric(jumin2)) {
                alert("주민등록번호 뒷자리를 숫자로 입력하세요.");
                return false;
        }
        // 길이가 7이 아닌 경우
        if (jumin2.length != 7) {
                alert("주민등록번호 뒷자리를 다시 입력하세요.");
                return false;
        }
        // 성별부분이 1 ~ 4 가 아닌 경우
        if (genda < "1" || genda > "4") {
                alert("주민등록번호 뒷자리를 다시 입력하세요.");
                return false;
        }
        // 연도 계산 - 1 또는 2: 1900년대, 3 또는 4: 2000년대
        cc = (genda == "1" || genda == "2") ? "19" : "20";
        // 첫번째 자료에서 연월일(YYMMDD) 형식 중 날짜 형식 검사
        if (isYYYYMMDD(parseInt(cc+yy), parseInt(mm), parseInt(dd)) == false) {
                alert("주민등록번호 앞자리를 다시 입력하세요.");
                return false;
        }
        // Check Digit 검사
        if (!isSSN(jumin1, jumin2)) {
                alert("입력한 주민등록번호를 검토한 후, 다시 입력하세요.");
                return false;
        }
        return true;
}

// 사업자등록번호 체크
function check_busino(obj) {
				var vencod = obj.value;
				if(vencod.length < 1) {
					alert(obj.exp+"을 입력해 주세요.");
					return false;
				}
        var sum = 0;
        var getlist =new Array(10);
        var chkvalue =new Array("1","3","7","1","3","7","1","3","5");
        for(var i=0; i<10; i++) { getlist[i] = vencod.substring(i, i+1); }
        for(var i=0; i<9; i++) { sum += getlist[i]*chkvalue[i]; }
        sum = sum + parseInt((getlist[8]*5)/10);
        sidliy = sum % 10;
        sidchk = 0;
        if(sidliy != 0) { sidchk = 10 - sidliy; }
        else { sidchk = 0; }
        if(sidchk != getlist[9]) {
        	alert(obj.exp + "의 형식이 아닙니다.\n다시 확인하시기 바랍니다.");
        	return false;
        }
        return true;
}


function isYYYYMMDD(y, m, d) {
        switch (m) {
        case 2:        // 2월의 경우
                if (d > 29) return false;
                if (d == 29) {
                        // 2월 29의 경우 당해가 윤년인지를 확인
                        if ((y % 4 != 0) || (y % 100 == 0) && (y % 400 != 0))
                                return false;
                }
                break;
        case 4:        // 작은 달의 경우
        case 6:
        case 9:
        case 11:
                if (d == 31) return false;
        }
        // 큰 달의 경우
        return true;
}
function isNumeric(s) {
        for (i=0; i<s.length; i++) {
                c = s.substr(i, 1);
                if (c < "0" || c > "9") return false;
        }
        return true;
}
function isLeapYear(y) {
        if (y < 100)
        y = y + 1900;
        if ( (y % 4 == 0) && (y % 100 != 0) || (y % 400 == 0) ) {
                return true;
        } else {
                return false;
        }
}
function getNumberOfDate(yy, mm) {
        month = new Array(29,31,28,31,30,31,30,31,31,30,31,30,31);
        if (mm == 2 && isLeapYear(yy)) mm = 0;
        return month[mm];
}
function isSSN(s1, s2) {
        n = 2;
        sum = 0;
        for (i=0; i<s1.length; i++)
                sum += parseInt(s1.substr(i, 1)) * n++;
        for (i=0; i<s2.length-1; i++) {
                sum += parseInt(s2.substr(i, 1)) * n++;
                if (n == 10) n = 2;
        }
        c = 11 - sum % 11;
        if (c == 11) c = 1;
        if (c == 10) c = 0;
        if (c != parseInt(s2.substr(6, 1))) return false;
        else return true;
}

function numOnly(obj,isCash){
  //사용예 : <input type="text" name="text" onKeyUp="javascript:numOnly(this,true);">
  //세자리 콤마 사용시 true , 숫자만 입력 시 false
  if (event.keyCode == 9 || event.keyCode == 37 || event.keyCode == 39) return;
  var returnValue = "";
  for (var i = 0; i < obj.value.length; i++){
    if (obj.value.charAt(i) >= "0" && obj.value.charAt(i) <= "9"){
      returnValue += obj.value.charAt(i);
    }else{
    returnValue += "";
    }
  }

  if (isCash){
    obj.value = cashReturn(returnValue);
    return;
  }
  obj.focus();
  obj.value = returnValue;
}

function cashReturn(numValue){
  //numOnly함수에 마지막 파라미터를 true로 주고 numOnly를 부른다.
  var cashReturn = "";
  for (var i = numValue.length-1; i >= 0; i--){
     cashReturn = numValue.charAt(i) + cashReturn;
    if (i != 0 && i%3 == numValue.length%3) cashReturn = "," + cashReturn;
  }
  if(cashReturn == ""){
    cashReturn = 0;
  }
  return cashReturn;
}


//용    도: 입력값이 이메일 형식인지 체크
// return :  boolean
function isValidEmail(input) {
    // var format = /^(\S+)@(\S+)\.([A-Za-z]+)$/;
    var format = /^((\w|[\-\.])+)@((\w|[\-\.])+)\.([A-Za-z]+)$/;
    return isValidFormat(input,format);
}

function isValidEmailAlert(input) {
    var ret=isValidEmail(input);
    if(!ret) {
        alert("이메일 입력형식이 잘못되었습니다. \n 확인후 다시 입력해주세요");
    }
    return ret;
}

// 용    도: 입력값이 사용자가 정의한 포맷 형식인지 체크
// return :  boolean
function isValidFormat(input,format) {
    if (input.value.search(format) != -1) {
        return true; //올바른 포맷 형식
    }
    return false;
}
function	chkEng(obj)	{
	for (i = 0; i < obj.value.length; i++)	{
		if (obj.value.charAt(i) >= 'a' && obj.value.charAt(i) <= 'z')	{	continue;	}
		else if (obj.value.charAt(i) >= 'A' && obj.value.charAt(i) <= 'Z')	{	continue;	}
		else {	return false;	}
	}
	return true;
}

function htmlToText(str)
{
	str = str.replaceAll("&nbsp;", " ");
	str = str.replaceAll("&quot;", "\"");
	str = str.replaceAll("&#39;", "\'");
	str = str.replaceAll("&lt;", "<");
	str = str.replaceAll("&gt;", ">");
	str = str.replaceAll("<br>", "\n");

	return str;
}

function htmlToTextarea(str)
{
	str = str.replaceAll("&nbsp;", " ");
	str = str.replaceAll("&quot;", "\"");
	str = str.replaceAll("&#39;", "\'");
	str = str.replaceAll("&lt;", "<");
	str = str.replaceAll("&gt;", ">");

	return str;
}

function textToHtml(str)
{
	str = str.replaceAll(" ", "&nbsp;");
	str = str.replaceAll("\"", "&quot;");
	str = str.replaceAll("\'", "&#39;");
	str = str.replaceAll("<", "&lt;");
	str = str.replaceAll(">", "&gt;");
	str = str.replaceAll("\n", "<br>");

	return str;
}


//파일전체선택해제
function FileCheckMode(){
	var frm = document.fileForm;

	if ( typeof(frm.chk)!="undefined" )
	{
		if(typeof(frm.chk.length)=="undefined"){
			frm.chk.checked = frm.chkMode.checked;
		}
		else{
			for(i=0;i<frm.chk.length;i++){
				frm.chk[i].checked = frm.chkMode.checked;
			}
		}
	}
}

function ltrim(para)
{
    while(para.substring(0,1) == ' ')
        para = para.substring(1, para.length);
    return para;
}

function rtrim(para)
{
    while(para.substring(para.length-1, para.length) == ' ')
        para = para.substring(0, para.length-1);
    return para;
}